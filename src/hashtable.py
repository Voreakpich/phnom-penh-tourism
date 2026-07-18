import csv
import os


class Attraction:
    def __init__(self, place_id, name, category, description, price):
        self.id = place_id
        self.name = name
        self.category = category
        self.description = description
        self.price = self._parse_price(price)

        # Older parts of the app (recommend, main menu) expect these fields.
        # Places.csv doesn't provide them, so we default them sensibly.
        self.time_needed = 1.5     # hours, generic estimate
        self.is_seasonal = False   # nothing in Places.csv is a seasonal event
        self.months = []

    @staticmethod
    def _parse_price(raw_price):
        """
        Prices in Places.csv look like '10+', '0', '2.5+' meaning
        "starting from $X". Strip the '+' and convert to float.
        """
        cleaned = str(raw_price).strip().replace('+', '')
        try:
            return float(cleaned)
        except ValueError:
            return 0.0


class AttractionHashTable:
    def __init__(self):
        self.table = {}

    def load_from_csv(self, filename="Places.csv"):
        """Finds the CSV file based on exactly where this script file lives."""
        # This gets the absolute folder path of hashtable.py
        script_dir = os.path.dirname(os.path.abspath(__file__))
        filepath = os.path.join(script_dir, "..", "data", filename)

        # Fallback to current working directory if it's not in the script directory
        if not os.path.exists(filepath):
            filepath = filename

        # Windows tools (Notepad, Excel) often save CSVs as 'cp1252' (ANSI),
        # not UTF-8, so accented characters like é come through as raw bytes
        # that break a strict utf-8 read. Try a few encodings in order.
        encodings_to_try = ['utf-8-sig', 'utf-8', 'cp1252', 'latin-1']
        last_error = None

        for encoding in encodings_to_try:
            try:
                with open(filepath, mode='r', encoding=encoding) as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        attraction = Attraction(
                            place_id=row['ID'],
                            name=row['Location'],
                            category=row['Category'],
                            description=row['Description'],
                            price=row['Price']
                        )
                        self.table[attraction.name] = attraction
                print(f"✅ Successfully loaded {len(self.table)} locations into the system!")
                return
            except UnicodeDecodeError as e:
                last_error = e
                self.table = {}   # reset partial data and try the next encoding
                continue
            except Exception as e:
                print(f"❌ Error: Could not load data. Details: {e}")
                return

        print(f"❌ Error: Could not decode {filename} with any known encoding. Details: {last_error}")

    def get(self, user_input):
        if not user_input:
            return None
        search_query = user_input.strip().lower()
        if search_query.endswith('s') and len(search_query) > 3:
            search_query = search_query[:-1]

        for key_name in self.table.keys():
            cleaned_key = key_name.lower()
            if search_query in cleaned_key or cleaned_key in search_query:
                return self.table[key_name]
        return None

    def get_all(self):
        return list(self.table.values())