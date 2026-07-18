class TouristHighlights:
    def __init__(self):
        self.hooks = {
            "Royal Palace": "Home of the King!",
            "National Museum": "Best Khmer art collection!",
            "Toul Sleng Genocide Museum": "Important historical site.",
            "Preah srey Icanavarman Musuem": "A deep dive into economic history.",
            "Killing Fields of Choeung Ek": "Sobering history.",
            "Wat Phnom": "The birthplace of the city!",
            "Vattanak Building": "Experience high-class shopping and views!",
            "Central Market": "Famous Art Deco architecture!",
            "Night Market": "Great for street food and souvenirs!",
            "Olympyia": "Shopping, dining and entertainment all in one!",
            "Chip Mong Noro Lane": "Popular chill spot for locals!",
            "Nagaworld": "Luxury entertainment complex!",
            "Riverside": "Enjoy a scenic sunset walk!",
            "Basac Land": "Vibrant nightlife and eateries!",
            "Café Lounge": "Perfect for a flowery photoshoot!",
            "House of fae": "Step into a fairytale cafe!",
            "Maloop": "Relaxing and soft vibes.",
            "National Library": "A quiet escape with classic architecture.",
            "The Queen Mother Library (QML)": "Modern library for research and reading.",
            "LH&SN Café + Bisto": "Fancy cafe with a nice view.",
            "LA. CHRONIQUE": "Minimalist cafe with great aesthetics.",
            "Kinin": "Outdoor vibes and great drinks.",
            "PH Euro Park": "European style park for photos!",
            "Boobarae": "Treat yourself to a relaxing spa day!",
            "Jol Mlob": "Premium care for your skin and body.",
            "VICCI Beauty Bar": "Get glammed up!"
        }

    def get_hook(self, name):
        return self.hooks.get(name, "Highly recommended!")
