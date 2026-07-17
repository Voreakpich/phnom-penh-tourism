"""
Hash Table Module
-----------------
Stores all 20 attractions and seasonal events in a Python dictionary
(hash table) for O(1) lookup by name.

Also handles CSV read/write so that user session data is persisted
alongside the attraction data.
"""

import sqlite3
import os
from datetime import datetime


class Attraction:
    """Single attraction or seasonal event."""

    def __init__(self, name, category, price, time_needed,
                 description, is_seasonal=False, months=None):
        self.name = name
        self.category = category
        self.price = price
        self.time_needed = time_needed
        self.description = description
        self.is_seasonal = is_seasonal
        self.months = months if months else []


class HashTable:
    """Hash-table wrapper around Python dict for attraction storage
    and SQLite-based user-session persistence."""

    def __init__(self, db_file="tourism_data.db"):
        self.attractions = {}        # key: name  →  value: Attraction
        self.db_file = db_file
        self._load_attractions()
        self._init_db()

    # ── Build the attraction hash table ─────────────────────────────
    def _load_attractions(self):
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

        for p in places:
            self.attractions[p.name] = p

    # ── Lookup ──────────────────────────────────────────────────────
    def search(self, name):
        """Return an Attraction or None (O(1) lookup)."""
        return self.attractions.get(name)

    def all_attractions(self):
        """Return every Attraction object."""
        return self.attractions.values()

    def all_names(self):
        """Return every attraction name (keys of the hash table)."""
        return self.attractions.keys()

    # ── SQLite: initialise ──────────────────────────────────────────
    def _init_db(self):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                user_name TEXT,
                interest TEXT,
                budget_usd REAL,
                budget_level TEXT,
                days INTEGER,
                visit_month INTEGER,
                recommendations TEXT,
                suggested_route TEXT
            )
        ''')
        conn.commit()
        conn.close()

    # ── SQLite: save one session ────────────────────────────────────
    def save_user_session(self, user_name, interest, budget_usd,
                          budget_level, days, visit_month,
                          recommendations, route):
        rec_names = "; ".join([a.name for a in recommendations])
        route_str = " -> ".join(route) if route else "N/A"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO user_sessions (
                timestamp, user_name, interest, budget_usd, budget_level,
                days, visit_month, recommendations, suggested_route
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (timestamp, user_name, interest, budget_usd, budget_level,
              days, visit_month, rec_names, route_str))
        conn.commit()
        conn.close()

    # ── SQLite: load all sessions ───────────────────────────────────
    def load_user_history(self):
        if not os.path.exists(self.db_file):
            print("No past sessions recorded yet.")
            return {}

        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM user_sessions')
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            print("No past sessions recorded yet.")
            return {}

        print(f"\n{'='*65}")
        print(f"   Past User Sessions  ({len(rows)} record(s))")
        print(f"{'='*65}")
        history = {}
        for idx, row in enumerate(rows):
            record = dict(row)
            history[idx] = record
            print(f"\n  Session #{record['id']}")
            print(f"    Date       : {record['timestamp']}")
            print(f"    Name       : {record['user_name']}")
            print(f"    Interest   : {record['interest']}")
            print(f"    Budget     : ${record['budget_usd']} ({record['budget_level']})")
            print(f"    Days       : {record['days']}")
            print(f"    Month      : {record['visit_month']}")
            print(f"    Recs       : {record['recommendations']}")
            print(f"    Route      : {record['suggested_route']}")
        return history
