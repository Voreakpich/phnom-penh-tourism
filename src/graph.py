"""
Graph Module
------------
Models the road network between Phnom Penh attractions as a
weighted undirected graph (adjacency list).  Uses Dijkstra's
algorithm to find the shortest travel-time route.
"""

from collections import defaultdict
import heapq


class TourismGraph:
    """Weighted undirected graph with Dijkstra shortest-path."""

    def __init__(self):
        self.adj = defaultdict(list)   # node → [(neighbour, weight), …]

    def build_connections(self):
        self._build_edges()

    # ── Build the edge list ─────────────────────────────────────────
    def _build_edges(self):
        connections = [
            ("Royal Palace", "National Museum", 10),
            ("Royal Palace", "Riverside", 8),
            ("National Museum", "Wat Phnom", 15),
            ("Wat Phnom", "National Library", 10),
            ("National Library", "Vattanak Building", 5),
            ("Vattanak Building", "Central Market", 10),
            ("Central Market", "Night Market", 10),
            ("Night Market", "Riverside", 5),
            ("Riverside", "Nagaworld", 15),
            ("Nagaworld", "Basac Land", 10),
            ("Basac Land", "Olympyia", 20),
            ("Olympyia", "Toul Sleng Genocide Museum", 15),
            ("Toul Sleng Genocide Museum", "Killing Fields of Choeung Ek", 30),
            ("Toul Sleng Genocide Museum", "Preah srey Icanavarman Musuem", 10),
            ("Basac Land", "Chip Mong Noro Lane", 15),
            ("Chip Mong Noro Lane", "Maloop", 10),
            ("Maloop", "Café Lounge", 5),
            ("Café Lounge", "House of fae", 5),
            ("House of fae", "LH&SN Café + Bisto", 15),
            ("LH&SN Café + Bisto", "LA. CHRONIQUE", 10),
            ("LA. CHRONIQUE", "Kinin", 10),
            ("Kinin", "PH Euro Park", 30),
            ("PH Euro Park", "The Queen Mother Library (QML)", 25),
            ("Vattanak Building", "Boobarae", 15),
            ("Boobarae", "Jol Mlob", 10),
            ("Jol Mlob", "VICCI Beauty Bar", 10),
            ("VICCI Beauty Bar", "Central Market", 15)
        ]

        for a, b, t in connections:
            self.adj[a].append((b, t))
            self.adj[b].append((a, t))

    # ── Dijkstra's algorithm ────────────────────────────────────────
    def shortest_path(self, start, end, all_nodes):
        """
        Compute the shortest path from *start* to *end*.

        Parameters
        ----------
        start     : str           – source node name
        end       : str           – destination node name
        all_nodes : iterable[str] – every node in the system
                                    (needed to initialise distances)

        Returns
        -------
        list[str] | None – ordered list of nodes on the shortest
                           path, or None if unreachable.
        """
        distances = {node: float('inf') for node in all_nodes}
        distances[start] = 0
        previous = {node: None for node in all_nodes}
        pq = [(0, start)]

        while pq:
            dist, current = heapq.heappop(pq)
            if dist > distances[current]:
                continue
            for neighbour, weight in self.adj.get(current, []):
                new_dist = dist + weight
                if new_dist < distances[neighbour]:
                    distances[neighbour] = new_dist
                    previous[neighbour] = current
                    heapq.heappush(pq, (new_dist, neighbour))

        # Reconstruct path
        path = []
        current = end
        while current:
            path.append(current)
            current = previous[current]

        path.reverse()
        return path if path and path[0] == start else None
