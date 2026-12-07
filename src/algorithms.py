from itertools import permutations

from .cost import distance_matrix, tour_length


def brute_force(points):
    """Exact. Tries every order with node 0 fixed first. Small instances only."""
    n = len(points)
    if n <= 3:
        return list(range(n))
    if n > 11:
        raise ValueError("brute force is only for small instances (n <= 11)")
    best, best_len = None, float("inf")
    for perm in permutations(range(1, n)):
        tour = [0, *perm]
        length = tour_length(points, tour)
        if length < best_len:
            best, best_len = tour, length
    return best


def nearest_neighbour(points, start=0):
    """Heuristic. From the current node always go to the closest unvisited one."""
    n = len(points)
    if n == 0:
        return []
    d = distance_matrix(points)
    unvisited = set(range(n))
    unvisited.remove(start)
    tour = [start]
    while unvisited:
        last = tour[-1]
        nxt = min(unvisited, key=lambda j: d[last][j])
        tour.append(nxt)
        unvisited.remove(nxt)
    return tour


def two_opt(points, tour):
    """Improve a tour: reverse a segment whenever that shortens the tour,
    repeat until no reversal helps (local optimum)."""
    d = distance_matrix(points)
    n = len(tour)
    tour = list(tour)
    improved = True
    while improved:
        improved = False
        for i in range(n - 1):
            for j in range(i + 2, n):
                if i == 0 and j == n - 1:
                    continue  # same two edges, nothing to change
                a, b = tour[i], tour[i + 1]
                c, e = tour[j], tour[(j + 1) % n]
                if d[a][c] + d[b][e] < d[a][b] + d[c][e] - 1e-12:
                    tour[i + 1:j + 1] = reversed(tour[i + 1:j + 1])
                    improved = True
    return tour


def nn_two_opt(points):
    """Main algorithm: nearest neighbour start, then 2-opt improvement."""
    return two_opt(points, nearest_neighbour(points))


ALGORITHMS = {
    "brute": brute_force,
    "nn": nearest_neighbour,
    "nn2opt": nn_two_opt,
}