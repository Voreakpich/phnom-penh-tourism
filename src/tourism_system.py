from collections import defaultdict
import heapq
import csv
import os
from datetime import datetime


class Attraction:
    def __init__(self, name, category, price, time_needed, description, is_seasonal=False, months=None):
        self.name = name
        self.category = category
        self.price = price
        self.time_needed = time_needed
        self.description = description
        self.is_seasonal = is_seasonal
        self.months = months if months else []


class TourismSystem:
    def __init__(self):
        self.attractions = {}          # Hash Table for fast lookup
        self.graph = defaultdict(list)  # Graph for route planning
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.csv_file = os.path.join(script_dir, "..", "data", "user_data.csv")
        self.build_data()
        self._init_csv()

    # ── CSV Initialization ──────────────────────────────────────────
    def _init_csv(self):
        """Create the CSV file with headers if it doesn't already exist."""
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "timestamp",
                    "user_name",
                    "interest",
                    "budget_usd",
                    "budget_level",
                    "days",
                    "visit_month",
                    "recommendations",
                    "suggested_route",
                ])

    # ── Save a user session to CSV ──────────────────────────────────
    def save_user_session(self, user_name, interest, budget_usd, budget_level,
                          days, visit_month, recommendations, route):
        """Append one row of user interaction data to the CSV file."""
        rec_names = "; ".join([attr.name for attr in recommendations])
        route_str = " -> ".join(route) if route else "N/A"
        with open(self.csv_file, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                user_name,
                interest,
                budget_usd,
                budget_level,
                days,
                visit_month,
                rec_names,
                route_str,
            ])

    # ── Load & display past sessions from CSV (Hash‑Table style) ───
    def load_user_history(self):
        """Read all rows from the CSV into a list‑of‑dicts (hash‑table keyed
        by row index) and print them."""
        if not os.path.exists(self.csv_file):
            print("No user history found.")
            return []

        history = {}  # hash table: index -> record dict
        with open(self.csv_file, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):
                history[idx] = row

        if not history:
            print("No past sessions recorded yet.")
            return []

        print(f"\n{'='*65}")
        print(f"   Past User Sessions  ({len(history)} record(s))")
        print(f"{'='*65}")
        for idx, record in history.items():
            print(f"\n  Session #{idx + 1}")
            print(f"    Date       : {record['timestamp']}")
            print(f"    Name       : {record['user_name']}")
            print(f"    Interest   : {record['interest']}")
            print(f"    Budget     : ${record['budget_usd']} ({record['budget_level']})")
            print(f"    Days       : {record['days']}")
            print(f"    Month      : {record['visit_month']}")
            print(f"    Recs       : {record['recommendations']}")
            print(f"    Route      : {record['suggested_route']}")
        return history

    # ── Build attraction data (Hash Table) ──────────────────────────
    def build_data(self):
        places = [
            # Permanent attractions
            Attraction("Royal Palace", "Culture", 10, 2,
                        "Beautiful royal residence and gardens"),
            Attraction("National Museum", "Culture", 5, 1.5,
                        "Khmer art and artifacts"),
            Attraction("Wat Phnom", "Religion", 1, 1,
                        "Historic hill temple"),
            Attraction("Independence Monument", "Landmark", 0, 0.5,
                        "National landmark"),
            Attraction("Tuol Sleng Genocide Museum", "History", 5, 2,
                        "Important dark history site"),
            Attraction("Killing Fields of Choeung Ek", "History", 5, 1.5,
                        "Memorial site"),
            Attraction("Central Market", "Shopping", 0, 1.5,
                        "Iconic market for shopping"),
            Attraction("Russian Market", "Shopping", 0, 1.5,
                        "Local food and goods"),
            Attraction("Sisowath Quay", "Relax", 0, 2,
                        "Beautiful riverside promenade"),
            Attraction("Aeon Mall Sen Sok", "Shopping", 0, 2,
                        "Modern shopping mall"),
            Attraction("Olympic Stadium", "Sport", 0, 1,
                        "Large stadium area"),
            Attraction("Phnom Penh Tower", "View", 10, 1,
                        "Panoramic city view"),
            Attraction("Wat Ounalom", "Religion", 0, 1,
                        "Ancient Buddhist temple"),
            Attraction("Street 51", "Nightlife", 0, 2,
                        "Restaurants and bars"),
            Attraction("Orussey Market", "Shopping", 0, 1,
                        "Busy local market"),

            # Seasonal events
            Attraction("Khmer New Year Celebration", "Festival", 0, 3,
                        "Biggest festival with dances, games and fireworks",
                        True, [4]),
            Attraction("Pchum Ben Festival", "Festival", 0, 2,
                        "Ancestor worship ceremonies",
                        True, [9, 10]),
            Attraction("Water Festival (Bon Om Touk)", "Festival", 0, 3,
                        "Exciting boat races",
                        True, [11]),
            Attraction("Chinese New Year Celebration", "Festival", 0, 2,
                        "Dragon dances",
                        True, [1, 2]),
            Attraction("Night Market & Light Festival", "Festival", 0, 2,
                        "Beautiful lights and market",
                        True, [12, 1]),
        ]

        # Store in hash table (dict keyed by name)
        for p in places:
            self.attractions[p.name] = p

        # Graph connections (travel time in minutes)
        connections = [
            ("Royal Palace", "National Museum", 10),
            ("Royal Palace", "Sisowath Quay", 8),
            ("National Museum", "Wat Phnom", 15),
            ("Wat Phnom", "Independence Monument", 20),
            ("Independence Monument", "Sisowath Quay", 12),
            ("Sisowath Quay", "Street 51", 10),
            ("Central Market", "Royal Palace", 15),
            ("Russian Market", "Aeon Mall Sen Sok", 25),
            ("Tuol Sleng Genocide Museum", "Killing Fields of Choeung Ek", 30),
            ("Phnom Penh Tower", "Aeon Mall Sen Sok", 20),
            ("Sisowath Quay", "Khmer New Year Celebration", 5),
            ("Central Market", "Russian Market", 20),
            ("Central Market", "Orussey Market", 15),
        ]

        for a, b, t in connections:
            self.graph[a].append((b, t))
            self.graph[b].append((a, t))

    # ── Budget classifier (Decision Tree node) ──────────────────────
    def classify_budget(self, amount):
        if amount < 20:
            return "low"
        elif amount < 60:
            return "medium"
        else:
            return "high"

    # ── Recommendation engine (Decision Tree) ───────────────────────
    def recommend(self, interest, budget_level, days, month):
        recommendations = []

        for attr in self.attractions.values():
            score = 0

            interest_lower = interest.lower()
            # Interest matching
            if interest_lower in attr.category.lower() or interest_lower in attr.name.lower():
                score += 10
            if interest_lower == "shopping" and attr.category == "Shopping":
                score += 10
            if interest_lower == "culture" and attr.category in ["Culture", "Religion", "History"]:
                score += 8
            if interest_lower == "festival" and attr.is_seasonal:
                score += 12

            # Seasonal bonus
            if attr.is_seasonal and month in attr.months:
                score += 6

            # Budget filter
            if budget_level == "low" and attr.price > 5:
                score -= 5
            elif budget_level == "medium" and attr.price > 15:
                score -= 3

            if score > 0:
                recommendations.append((score, attr))

        recommendations.sort(reverse=True, key=lambda x: x[0])
        return [attr for _, attr in recommendations[:7]]

    # ── Dijkstra shortest path (Graph) ──────────────────────────────
    def shortest_path(self, start, end):
        distances = {node: float('inf') for node in self.attractions}
        distances[start] = 0
        pq = [(0, start)]
        previous = {node: None for node in self.attractions}

        while pq:
            dist, current = heapq.heappop(pq)
            if dist > distances[current]:
                continue
            for neighbor, time in self.graph.get(current, []):
                new_dist = dist + time
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current
                    heapq.heappush(pq, (new_dist, neighbor))

        path = []
        current = end
        while current:
            path.append(current)
            current = previous[current]
        return path[::-1] if path and path[-1] == start else None

    # ── Main menu ───────────────────────────────────────────────────
    def run(self):
        print("=" * 65)
        print("   Phnom Penh Tourism Recommendation System")
        print("=" * 65)

        while True:
            print("\n--- Main Menu ---")
            print("1. Get Personalized Recommendation")
            print("2. Search a Specific Place")
            print("3. View Past User Sessions")
            print("4. Exit")

            choice = input("\nEnter your choice (1-4): ").strip()

            # ── Option 1: Personalized recommendation ───────────────
            if choice == "1":
                print("\n--- Tell us about your trip ---")

                user_name = input("What is your name? : ").strip()
                interest = input(
                    "What are you interested in? "
                    "(culture, shopping, festival, relax, history): "
                ).strip()

                # Budget input with validation
                try:
                    money = float(input(
                        "How much money (in USD) do you have for "
                        "attractions & activities? : $"
                    ))
                    budget_level = self.classify_budget(money)
                    print(f"  -> Your budget level: {budget_level.upper()}")
                except ValueError:
                    print("Invalid input! Using Medium budget by default.")
                    money = 40.0
                    budget_level = "medium"

                try:
                    days = int(input("How many days do you have? (1-3): "))
                    days = max(1, min(days, 3))
                except ValueError:
                    print("Invalid input! Using 1 day by default.")
                    days = 1

                try:
                    month = int(input("Which month are you visiting? (1-12): "))
                    month = max(1, min(month, 12))
                except ValueError:
                    print("Invalid input! Using current month.")
                    month = datetime.now().month

                recs = self.recommend(interest, budget_level, days, month)

                # Display recommendations
                print(f"\n{'='*55}")
                print(f"  Best recommendations for you  (Budget: ${money})")
                print(f"{'='*55}")
                for i, attr in enumerate(recs, 1):
                    season = "  [SEASONAL EVENT]" if attr.is_seasonal else ""
                    print(f"  {i}. {attr.name}{season}")
                    print(f"     {attr.description}")
                    print(f"     Entry: ${attr.price}  |  Time: {attr.time_needed} hrs\n")

                # Suggested route via Dijkstra
                route = None
                if len(recs) >= 2:
                    route = self.shortest_path(recs[0].name, recs[1].name)
                    if route:
                        print("  Suggested Route:")
                        print("  " + " -> ".join(route))

                # Save session to CSV
                self.save_user_session(
                    user_name, interest, money, budget_level,
                    days, month, recs, route
                )
                print("\n  [Session saved to user_data.csv]")

            # ── Option 2: Search a place ────────────────────────────
            elif choice == "2":
                name = input("\nEnter place name: ").strip()
                if name in self.attractions:
                    attr = self.attractions[name]
                    print(f"\n  Found: {attr.name}")
                    print(f"    {attr.description}")
                    print(f"    Category: {attr.category}  |  Entry Fee: ${attr.price}")
                    if attr.is_seasonal:
                        print(f"    This is a Seasonal Event! (months: {attr.months})")
                else:
                    print("  Place not found. Try another name.")

            # ── Option 3: View past sessions ────────────────────────
            elif choice == "3":
                self.load_user_history()

            # ── Option 4: Exit ──────────────────────────────────────
            elif choice == "4":
                print("Thank you for using the system! "
                      "Safe travels in Phnom Penh! 🇰🇭")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    system = TourismSystem()
    system.run()
