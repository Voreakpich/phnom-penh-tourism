"""
Decision Tree Module
--------------------
Classifies tourist budget level and scores / ranks attractions
based on interest, budget, available days, and visiting month.
"""


class AttractionTree:
    """Simple decision-tree recommender."""

    def __init__(self):
        self.attractions = []
        
    def build_tree_from_list(self, attractions):
        self.attractions = attractions

    # ── Budget classification (first decision node) ─────────────────
    @staticmethod
    def classify_budget(amount):
        """
        Decision stump:
            amount < 20  →  'low'
            amount < 60  →  'medium'
            otherwise    →  'high'
        """
        if amount < 20:
            return "low"
        elif amount < 60:
            return "medium"
        else:
            return "high"

    # ── Recommendation scoring (tree traversal) ─────────────────────
    @staticmethod
    def recommend(attractions, interest, budget_level, days, month):
        """
        Walk through every attraction, compute a relevance score
        using branching conditions (interest, season, budget),
        then return the top-7 results sorted by score.

        Parameters
        ----------
        attractions : iterable of Attraction objects
        interest    : str   – user's interest keyword
        budget_level: str   – 'low', 'medium', or 'high'
        days        : int   – number of travel days
        month       : int   – visiting month (1-12)

        Returns
        -------
        list[Attraction]  – up to 7 best-matching attractions
        """
        scored = []

        for attr in attractions:
            score = 0
            interest_lower = interest.lower()

            # ── Branch 1: Interest matching ─────────────────────────
            if interest_lower in attr.category.lower() or \
               interest_lower in attr.name.lower():
                score += 10

            if interest_lower == "shopping" and attr.category == "Shopping":
                score += 10

            if interest_lower == "culture" and \
               attr.category in ["Culture", "Religion", "History"]:
                score += 8

            if interest_lower == "festival" and attr.is_seasonal:
                score += 12

            # ── Branch 2: Seasonal bonus ────────────────────────────
            if attr.is_seasonal and month in attr.months:
                score += 6

            # ── Branch 3: Budget filter ─────────────────────────────
            if budget_level == "low" and attr.price > 5:
                score -= 5
            elif budget_level == "medium" and attr.price > 15:
                score -= 3
            # high budget → no penalty

            if score > 0:
                scored.append((score, attr))

        scored.sort(reverse=True, key=lambda x: x[0])
        return [attr for _, attr in scored[:7]]
