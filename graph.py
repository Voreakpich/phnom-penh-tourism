"""
Graph Module
------------
Models the road network between Phnom Penh attractions as a
weighted undirected graph (adjacency list).  Uses Dijkstra's
algorithm to find the shortest travel-time route.
"""

from collections import defaultdict
import heapq


class Graph:
    """Weighted undirected graph with Dijkstra shortest-path."""

    def __init__(self):
        self.adj = defaultdict(list)   # node → [(neighbour, weight), …]
        self._build_edges()

    # ── Build the edge list ─────────────────────────────────────────
    def _build_edges(self):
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
