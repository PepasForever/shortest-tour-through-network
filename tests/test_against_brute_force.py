import random

from src.algorithms import brute_force, nearest_neighbour, nn_two_opt
from src.cost import is_valid_tour, tour_length


def random_instance(rng, n):
    return [{"id": i, "x": rng.randint(0, 100), "y": rng.randint(0, 100)} for i in range(n)]


def test_heuristics_against_brute_force_100_instances():
    rng = random.Random(1)
    exact_hits_nn = 0
    exact_hits_2opt = 0
    gaps_nn = []
    gaps_2opt = []

    for _ in range(100):
        pts = random_instance(rng, n=rng.randint(4, 8))
        opt_tour = brute_force(pts)
        opt_len = tour_length(pts, opt_tour)

        nn_tour = nearest_neighbour(pts)
        opt2_tour = nn_two_opt(pts)

        assert is_valid_tour(pts, nn_tour)
        assert is_valid_tour(pts, opt2_tour)

        nn_len = tour_length(pts, nn_tour)
        opt2_len = tour_length(pts, opt2_tour)

        assert nn_len >= opt_len - 1e-9
        assert opt2_len >= opt_len - 1e-9
        assert opt2_len <= nn_len + 1e-9

        if abs(nn_len - opt_len) < 1e-9:
            exact_hits_nn += 1
        if abs(opt2_len - opt_len) < 1e-9:
            exact_hits_2opt += 1

        if opt_len > 0:
            gaps_nn.append((nn_len - opt_len) / opt_len * 100)
            gaps_2opt.append((opt2_len - opt_len) / opt_len * 100)

    avg_gap_nn = sum(gaps_nn) / len(gaps_nn)
    avg_gap_2opt = sum(gaps_2opt) / len(gaps_2opt)
    print(
        f"\n100 random small instances (seed=1): "
        f"NN exact={exact_hits_nn}/100 (avg gap={avg_gap_nn:.2f}%), "
        f"NN+2opt exact={exact_hits_2opt}/100 (avg gap={avg_gap_2opt:.2f}%)"
    )