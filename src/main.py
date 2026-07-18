from hashtable import AttractionHashTable
# pyrefly: ignore [missing-import]
from decision_tree import AttractionTree
from graph import TourismGraph
# pyrefly: ignore [missing-import]
from highlights import TouristHighlights
from auth import UserHashTable

class TourismSystemController:
    def __init__(self):
        self.users = UserHashTable()          # accounts persist in users.json
        self.current_user = None

        self.hash_table = AttractionHashTable()
        self.hash_table.load_from_csv("Places.csv")
        
        self.tree = AttractionTree()
        self.tree.build_tree_from_list(self.hash_table.get_all())
        
        self.graph = TourismGraph()
        self.graph.build_connections()
        
        self.promotions = TouristHighlights()

    def recommend(self, interest, budget_amount, month):
        recommendations = []
        all_places = self.hash_table.get_all()
        interest_lower = interest.lower().strip()
        
        # Phase 1: Try to find exact or category matches
        for attr in all_places:
            score = 0
            
            if interest_lower in attr.category.lower() or interest_lower in attr.name.lower():
                score += 10
            if interest_lower == "shopping" and attr.category == "Shopping":
                score += 10
            if interest_lower == "culture" and attr.category in ["Culture", "Religion", "History"]:
                score += 8
            if interest_lower == "festival" and attr.is_seasonal:
                score += 12
            if interest_lower == "relax" and attr.category == "Relax":
                score += 10
            
            if attr.is_seasonal:
                if month in attr.months: score += 15
                else: score = 0  # Skip seasonal events out of season
                
            if attr.price > budget_amount:
                score = 0
                
            if score > 0:
                recommendations.append((score, attr))
                
        # Phase 2: If zero interest matches found, grab generic top items within their budget!
        if not recommendations:
            print("\n💡 [Guide Tip]: We don't have an exact match for that activity, but here are iconic sights you can enjoy within your budget!")
            for attr in all_places:
                if not attr.is_seasonal and attr.price <= budget_amount:
                    # Score based on zero entry fees or signature spots first
                    fallback_score = 10 if attr.price == 0 else 5
                    recommendations.append((fallback_score, attr))
                    
        recommendations.sort(reverse=True, key=lambda x: x[0])
        return [attr for _, attr in recommendations[:6]]

    def auth_menu(self):
        """Shown before the app starts, and again after every logout."""
        while True:
            print("\n--- Welcome ---")
            print("1. Login")
            print("2. Register")
            print("3. Forgot Password")
            print("4. Exit")
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                username = input("Username: ").strip()
                password = input("Password: ").strip()
                success, msg = self.users.login(username, password)
                print(msg)
                if success:
                    self.current_user = username
                    return True

            elif choice == "2":
                print("\n--- Create Account ---")
                username = input("Choose a username: ").strip()
                email = input("Email: ").strip()
                password = input("Choose a password: ").strip()
                success, msg = self.users.register(username, email, password)
                print(msg)
                # loop back so they can log in right after registering

            elif choice == "3":
                username = input("Enter your username: ").strip()
                email = input("Enter your registered email: ").strip()
                sent, msg = self.users.request_password_reset(username, email)
                print(msg)
                if sent:
                    code = input("Enter the verification code you received: ").strip()
                    new_password = input("Enter your new password: ").strip()
                    ok, reset_msg = self.users.reset_password(username, code, new_password)
                    print(reset_msg)

            elif choice == "4":
                return False

    def run(self):
        print("="*65)
        print("   Phnom Penh Tourism Recommendation System")
        print("="*65)

        if not self.auth_menu():
            print("Goodbye! 🇰🇭")
            return

        while True:
            print(f"\n--- Main Menu (logged in as {self.current_user}) ---")
            print("1. Get Personalized Recommendation")
            print("2. Search a Specific Place")
            print("3. View User Data (Hash Table)")
            print("4. Logout")
            print("5. Exit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                name = input("Enter your name: ").strip()
                interest = input("What are you interested in? (culture, shopping, festival, relax, history): ").strip()
                try:
                    money = float(input("How much money (in USD) do you have? : $"))
                except ValueError:
                    money = 50.0
                
                try:
                    month = int(input("Which month are you visiting? (1-12): "))
                except ValueError:
                    month = 7
                
                recs = self.recommend(interest, money, month)
                
                print(f"\n🌟 Best matches for {name} (Budget: ${money}):")
                for i, attr in enumerate(recs, 1):
                    season = " ⭐ SEASONAL EVENT!" if attr.is_seasonal else ""
                    print(f"{i}. {attr.name}{season}")
                    print(f"   ✨ {self.promotions.get_hook(attr.name)}")
                    print(f"   {attr.description}")
                    print(f"   Entry: ${attr.price} | Time: {attr.time_needed} hours\n")
                
                if len(recs) >= 2:
                    print("Suggested Transit Route:")
                    path = self.graph.shortest_path(recs[0].name, recs[1].name, self.hash_table.table)
                    if path:
                        print(" → ".join(path))
                        
            elif choice == "2":
                name = input("\nEnter place name: ").strip()
                attr = self.hash_table.get(name)
                if attr:
                    print(f"\n✅ Found in Hash Table:\n   Name: {attr.name}")
                    print(f"   ✨ {self.promotions.get_hook(attr.name)}")
                    print(f"   Category: {attr.category}\n   Price: ${attr.price}\n   Info: {attr.description}")
                else:
                    print("❌ Place not found in Hash Table storage registry.")
                    
            elif choice == "3":
                self.users.show_structure()

            elif choice == "4":
                print(f"👋 Logged out. See you again soon, {self.current_user}!")
                self.current_user = None
                if not self.auth_menu():   # go back to login/register screen
                    print("Goodbye! 🇰🇭")
                    break

            elif choice == "5":
                print("Exiting System execution sequence. Safe travels! 🇰🇭")
                break

if __name__ == "__main__":
    app = TourismSystemController()
    app.run()