"""Cost function and feasibility check for the TSP.

Scenario mapping: points are network nodes, the distance between two
nodes is the latency of the link (illustrative units, ms).
"""
from math import dist


def tour_length(points, tour):
    """Total cost of the closed tour. Includes the edge last -> first."""
    total = 0
    for i in range(len(tour)):
        a = points[tour[i]]
        b = points[tour[(i + 1) % len(tour)]]
        total += dist((a["x"], a["y"]), (b["x"], b["y"]))
    return total


def is_valid_tour(points, tour):
    """Every node exactly once."""
    return sorted(tour) == list(range(len(points)))


def distance_matrix(points):
    """n x n matrix of distances (used by the algorithms for speed)."""
    return [[dist((a["x"], a["y"]), (b["x"], b["y"])) for b in points] for a in points]
