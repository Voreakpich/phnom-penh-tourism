"""
Main Module
-----------
Combines Hash Table, Decision Tree, and Graph into the
Phnom Penh Tourism Recommendation System CLI.
"""

from datetime import datetime
from hash_table import HashTable
from decision_tree import DecisionTree
from graph import Graph


def run():
    # Initialise the three core data structures
    hash_table = HashTable()          # Hash Table  (attractions + CSV)
    tree = DecisionTree()             # Decision Tree (recommend)
    graph = Graph()                   # Graph (Dijkstra route)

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

        # ── 1. Personalized recommendation ──────────────────────────
        if choice == "1":
            print("\n--- Tell us about your trip ---")

            user_name = input("What is your name? : ").strip()
            interest = input(
                "What are you interested in? "
                "(culture, shopping, festival, relax, history): "
            ).strip()

            # Budget
            try:
                money = float(input(
                    "How much money (in USD) do you have for "
                    "attractions & activities? : $"
                ))
                budget_level = tree.classify_budget(money)
                print(f"  -> Your budget level: {budget_level.upper()}")
            except ValueError:
                print("Invalid input! Using Medium budget by default.")
                money = 40.0
                budget_level = "medium"

            # Days
            try:
                days = int(input("How many days do you have? (1-3): "))
                days = max(1, min(days, 3))
            except ValueError:
                print("Invalid input! Using 1 day by default.")
                days = 1

            # Month
            try:
                month = int(input("Which month are you visiting? (1-12): "))
                month = max(1, min(month, 12))
            except ValueError:
                print("Invalid input! Using current month.")
                month = datetime.now().month

            # Get recommendations from Decision Tree
            recs = tree.recommend(
                hash_table.all_attractions(),
                interest, budget_level, days, month,
            )

            # Display
            print(f"\n{'='*55}")
            print(f"  Best recommendations for you  (Budget: ${money})")
            print(f"{'='*55}")
            for i, attr in enumerate(recs, 1):
                season = "  [SEASONAL EVENT]" if attr.is_seasonal else ""
                print(f"  {i}. {attr.name}{season}")
                print(f"     {attr.description}")
                print(f"     Entry: ${attr.price}  |  Time: {attr.time_needed} hrs\n")

            # Shortest route via Graph (Dijkstra)
            route = None
            if len(recs) >= 2:
                route = graph.shortest_path(
                    recs[0].name, recs[1].name,
                    hash_table.all_names(),
                )
                if route:
                    print("  Suggested Route:")
                    print("  " + " -> ".join(route))

            # Save session to CSV via Hash Table module
            hash_table.save_user_session(
                user_name, interest, money, budget_level,
                days, month, recs, route,
            )
            print("\n  [Session saved to user_data.csv]")

        # ── 2. Search a place (Hash Table lookup) ───────────────────
        elif choice == "2":
            name = input("\nEnter place name: ").strip()
            attr = hash_table.search(name)
            if attr:
                print(f"\n  Found: {attr.name}")
                print(f"    {attr.description}")
                print(f"    Category: {attr.category}  |  Entry Fee: ${attr.price}")
                if attr.is_seasonal:
                    print(f"    This is a Seasonal Event! (months: {attr.months})")
            else:
                print("  Place not found. Try another name.")

        # ── 3. View past sessions (CSV / Hash Table) ────────────────
        elif choice == "3":
            hash_table.load_user_history()

        # ── 4. Exit ─────────────────────────────────────────────────
        elif choice == "4":
            print("Thank you for using the system! "
                  "Safe travels in Phnom Penh! 🇰🇭")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    run()
