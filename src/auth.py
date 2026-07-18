"""
auth.py
--------
User account storage using a Hash Table with SEPARATE CHAINING.

HASH FUNCTION METHODS
----------------------
Three classic hash-function techniques are implemented and selectable:

1. DIVISION METHOD (a.k.a. modulo method)
   index = key_number % table_size
   Simple and fast. Works best when table_size is a prime number
   (avoids clustering when keys share common factors).

2. MULTIPLICATION METHOD (Knuth's method)
   index = floor( table_size * fractional_part(key_number * A) )
   where A = (sqrt(5) - 1) / 2  (the golden ratio constant, ~0.618...)
   Doesn't need table_size to be prime, and tends to spread keys
   more evenly than the division method for certain key patterns.

3. MID-SQUARE METHOD
   Square the key number, then take the middle digits of the result
   as the index (mod table_size). Squaring "mixes" the digits of the
   key so small differences in keys tend to land in very different
   buckets.

Since usernames are strings, not numbers, _string_to_number() first
folds the string into one big integer (treating it like a base-256
number) before any of the three methods above are applied.

Why chaining?
- Every bucket holds a linked list of nodes.
- Whichever hash method is chosen, two different usernames can still
  land in the same bucket (a "collision"). Chaining handles that by
  appending the new node onto that bucket's list instead of
  overwriting anything.
- Because register() walks the chain before inserting, it's how we
  detect and block duplicate usernames.

Why hashing the password too?
- We NEVER store the plain-text password anywhere.
- Each user gets a random "salt". The password is combined with the
  salt and run through SHA-256 before being saved.
- Even if two users pick the exact same password, their stored hashes
  will look completely different (because the salts differ) — this
  defeats attackers using precomputed "rainbow table" lookups.
- On login, we redo the same hash with the stored salt and compare.

Forgot password:
- request_password_reset() generates a random 6-digit code and attaches
  it to that user's node (with an expiry timestamp). Since this is a
  local console project with no real email service, the code is
  printed to the terminal to simulate delivery.
- verify_reset_code() checks the code matches and hasn't expired.
- reset_password() then sets a brand-new salted hash and clears the code
  so it can't be reused.
"""

import hashlib
import secrets
import csv
import os
import time
import math


class Node:
    """One entry in a bucket's chain."""
    def __init__(self, username, email, password_hash, salt):
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.salt = salt

        # Forgot-password support
        self.reset_code = None
        self.reset_expires = None

        self.next = None  # points to the next Node in this bucket (the "chain")


class UserHashTable:
    # Golden-ratio constant used by the multiplication method
    _A = (math.sqrt(5) - 1) / 2

    def __init__(self, size=101, storage_file="users.csv", hash_method="division"):
        """
        hash_method: "division" | "multiplication" | "mid_square"
        """
        self.size = size                    # prime number spreads keys more evenly
        self.buckets = [None] * self.size   # each slot starts as an empty chain
        self.count = 0
        self.hash_method = hash_method

        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.storage_file = os.path.join(script_dir, "..", "data", storage_file)
        self.load_from_file()

    # ---------- hash function methods ----------

    def _string_to_number(self, key):
        """Fold a username string into a single large integer."""
        num = 0
        for ch in key:
            num = num * 256 + ord(ch)
        return num

    def _division_method(self, key_num):
        return key_num % self.size

    def _multiplication_method(self, key_num):
        fractional_part = (key_num * self._A) % 1
        return int(self.size * fractional_part)

    def _mid_square_method(self, key_num):
        squared = str(key_num ** 2)
        digits_needed = len(str(self.size))          # how many digits we need
        mid = len(squared) // 2
        start = max(mid - digits_needed // 2, 0)
        mid_digits = squared[start:start + digits_needed] or squared
        return int(mid_digits) % self.size

    def _hash_index(self, username):
        """Turn a username string into a bucket index (0 .. size-1)."""
        key_num = self._string_to_number(username)

        if self.hash_method == "multiplication":
            return self._multiplication_method(key_num)
        elif self.hash_method == "mid_square":
            return self._mid_square_method(key_num)
        else:  # default: division method
            return self._division_method(key_num)

    def _hash_password(self, password, salt):
        """One-way hash of salt+password. Cannot be reversed back to the password."""
        return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

    # ---------- core chaining operations ----------

    def _find_node(self, username):
        """Walk the chain at username's bucket looking for a match."""
        index = self._hash_index(username)
        current = self.buckets[index]
        while current:
            if current.username == username:
                return current
            current = current.next
        return None

    def _find_by_email(self, email):
        """Search every chain for a matching email (used by forgot-password)."""
        email = email.strip().lower()
        for node in self.buckets:
            current = node
            while current:
                if current.email.lower() == email:
                    return current
                current = current.next
        return None

    def register(self, username, email, password):
        """
        Add a new user. Returns (success: bool, message: str).
        Blocks duplicate usernames (chaining lookup) AND duplicate emails.
        """
        username = username.strip()
        email = email.strip()

        if not username or not email or not password:
            return False, "❌ Username, email, and password cannot be empty."

        if "@" not in email or "." not in email:
            return False, "❌ Please enter a valid email address."

        # Duplicate check #1: username — this IS the chaining rule in action.
        if self._find_node(username) is not None:
            return False, f"❌ Username '{username}' is already taken."

        # Duplicate check #2: email, so one person can't register twice
        if self._find_by_email(email) is not None:
            return False, f"❌ An account with email '{email}' already exists."

        salt = secrets.token_hex(16)                       # random 32-char salt
        pw_hash = self._hash_password(password, salt)

        index = self._hash_index(username)
        new_node = Node(username, email, pw_hash, salt)

        # Insert at the HEAD of the chain (O(1) insert)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self.count += 1
        self.save_to_file()   # persist immediately so it survives a restart

        return True, f"✅ Account '{username}' registered successfully."

    def login(self, username, password):
        """
        Verify credentials. Returns (success: bool, message: str).
        """
        username = username.strip()
        node = self._find_node(username)

        if node is None:
            return False, "❌ No account found with that username."

        attempted_hash = self._hash_password(password, node.salt)
        if attempted_hash == node.password_hash:
            return True, f"✅ Welcome back, {username}!"
        else:
            return False, "❌ Incorrect password."

    # ---------- forgot password / verification code ----------

    def request_password_reset(self, username, email):
        """
        Verifies the username + email pair matches a real account (so a
        stranger who only guesses a username can't trigger a reset), then
        generates a 6-digit verification code. In a real app the code would
        be emailed; here it's printed to simulate delivery.
        Code expires after 5 minutes.
        """
        node = self._find_node(username.strip())
        if node is None:
            return False, "❌ No account found with that username."

        if node.email.strip().lower() != email.strip().lower():
            return False, "❌ That email doesn't match the one on file for this account."

        code = f"{secrets.randbelow(1000000):06d}"
        node.reset_code = code
        node.reset_expires = time.time() + 5 * 60  # 5 minutes from now

        print(f"\n🔐 (Simulated email to {node.email}) Your verification code is: {code}")
        print("   This code expires in 5 minutes.\n")

        return True, "✅ Verification code generated."

    def verify_reset_code(self, username, code):
        node = self._find_node(username.strip())
        if node is None:
            return False, "❌ No account found with that username."

        if node.reset_code is None:
            return False, "❌ No reset was requested for this account."

        if time.time() > node.reset_expires:
            node.reset_code = None
            node.reset_expires = None
            return False, "❌ That code has expired. Please request a new one."

        if code.strip() != node.reset_code:
            return False, "❌ Incorrect verification code."

        return True, "✅ Code verified."

    def reset_password(self, username, code, new_password):
        """Verifies the code one last time, then sets a brand-new password."""
        ok, msg = self.verify_reset_code(username, code)
        if not ok:
            return False, msg

        if not new_password:
            return False, "❌ New password cannot be empty."

        node = self._find_node(username.strip())
        node.salt = secrets.token_hex(16)
        node.password_hash = self._hash_password(new_password, node.salt)
        node.reset_code = None       # burn the code so it can't be reused
        node.reset_expires = None
        self.save_to_file()

        return True, "✅ Password has been reset. You can log in now."

    def change_password(self, username, old_password, new_password):
        ok, msg = self.login(username, old_password)
        if not ok:
            return False, "❌ Could not verify current password."
        node = self._find_node(username)
        node.salt = secrets.token_hex(16)
        node.password_hash = self._hash_password(new_password, node.salt)
        self.save_to_file()
        return True, "✅ Password updated."

    def delete_user(self, username, password):
        """Removes a user from their chain (demonstrates chain unlinking)."""
        ok, msg = self.login(username, password)
        if not ok:
            return False, msg

        index = self._hash_index(username)
        current = self.buckets[index]
        previous = None
        while current:
            if current.username == username:
                if previous is None:
                    self.buckets[index] = current.next   # was the head of the chain
                else:
                    previous.next = current.next          # skip over it
                self.count -= 1
                self.save_to_file()
                return True, f"✅ Account '{username}' deleted."
            previous = current
            current = current.next
        return False, "❌ User not found."

    # ---------- persistence (so accounts survive closing the program) ----------
    # Stored as a CSV file (username, email, password_hash, salt) so it's
    # easy to open in Excel/Notepad, same as Places.csv. The password itself
    # is NEVER written — only the salted SHA-256 hash.

    def save_to_file(self):
        """Flatten every chain into rows and write them as CSV."""
        with open(self.storage_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["username", "email", "password_hash", "salt"])
            for node in self.buckets:
                current = node
                while current:
                    writer.writerow([current.username, current.email, current.password_hash, current.salt])
                    current = current.next

    def load_from_file(self):
        """Rebuild the hash table (with chaining) from the saved CSV file."""
        if not os.path.exists(self.storage_file):
            return  # first run ever — nothing to load yet

        try:
            with open(self.storage_file, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for record in reader:
                    index = self._hash_index(record["username"])
                    new_node = Node(record["username"], record.get("email", ""), record["password_hash"], record["salt"])
                    new_node.next = self.buckets[index]   # re-insert using the same chaining rule
                    self.buckets[index] = new_node
                    self.count += 1
        except (OSError, csv.Error):
            return

    # ---------- utilities ----------

    def user_exists(self, username):
        return self._find_node(username.strip()) is not None

    def total_users(self):
        return self.count

    def get_all_usernames(self):
        """Returns every username currently stored, in bucket order."""
        names = []
        for node in self.buckets:
            current = node
            while current:
                names.append(current.username)
                current = current.next
        return names

    def show_structure(self):
        """
        Prints the hash table as a readable table: which bucket each user
        landed in, and the full chain if more than one user collided into
        the same bucket. Never prints password hashes.
        """
        print(f"\nHash method: {self.hash_method}   |   Table size: {self.size}   |   Total users: {self.count}")
        print("-" * 55)
        any_filled = False
        for i, node in enumerate(self.buckets):
            if node:
                any_filled = True
                chain = []
                current = node
                while current:
                    chain.append(current.username)
                    current = current.next
                if len(chain) > 1:
                    print(f"Bucket {i:>3}: {' -> '.join(chain)}   ⚠️ collision ({len(chain)} users chained)")
                else:
                    print(f"Bucket {i:>3}: {chain[0]}")
        if not any_filled:
            print("(No users registered yet.)")
        print("-" * 55)


# ---------------- demo ----------------
if __name__ == "__main__":
    print("=== Comparing the 3 hash function methods on the same usernames ===\n")
    test_names = ["sokha", "dara", "yuth", "channara", "sophea"]

    for method in ["division", "multiplication", "mid_square"]:
        t = UserHashTable(size=11, storage_file=f"demo_{method}.csv", hash_method=method)
        print(f"-- {method.upper()} METHOD --")
        for name in test_names:
            print(f"  '{name}' -> bucket {t._hash_index(name)}")
        if os.path.exists(t.storage_file):
            os.remove(t.storage_file)
        print()

    print("=== Register / login / duplicate / forgot-password demo ===\n")
    users = UserHashTable(storage_file="demo_users.csv")

    print(users.register("yuth", "phatyuthyou9@gmail.com", "19092006Yuth")[1])
    print(users.register("yuth", "other@gmail.com", "SomethingElse")[1])          # blocked: duplicate username
    print(users.register("someone", "phatyuthyou9@gmail.com", "AnotherPass")[1])  # blocked: duplicate email

    print(users.login("yuth", "wrongpass")[1])
    print(users.login("yuth", "19092006Yuth")[1])

    print(users.request_password_reset("yuth", "wrong@gmail.com")[1])             # blocked: email mismatch
    users.request_password_reset("yuth", "phatyuthyou9@gmail.com")
    node = users._find_node("yuth")
    print(users.reset_password("yuth", node.reset_code, "NewPass456!")[1])
    print(users.login("yuth", "NewPass456!")[1])

    print("\nBucket layout:")
    users.show_structure()
    print(f"\nTotal users: {users.total_users()}")

    os.remove(users.storage_file)