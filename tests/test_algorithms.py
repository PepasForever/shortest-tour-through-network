import glob

from src.algorithms import brute_force, nearest_neighbour, nn_two_opt, two_opt
from src.cost import is_valid_tour, tour_length
from src.model import load_instance

SQUARE_PATH = "data/small/small-square-01.json"


def test_brute_force_square_optimum_is_40():
    _, pts = load_instance(SQUARE_PATH)
    assert abs(tour_length(pts, brute_force(pts)) - 40) < 1e-9


def test_all_algorithms_return_valid_tours():
    for path in glob.glob("data/small/*.json") + glob.glob("data/medium/*.json"):
        _, pts = load_instance(path)
        for alg in (nearest_neighbour, nn_two_opt):
            assert is_valid_tour(pts, alg(pts)), (path, alg.__name__)


def test_heuristic_never_beats_the_optimum_on_small():
    for path in glob.glob("data/small/*.json"):
        _, pts = load_instance(path)
        opt = tour_length(pts, brute_force(pts))
        assert tour_length(pts, nn_two_opt(pts)) >= opt - 1e-9


def test_two_opt_never_makes_a_tour_worse():
    for path in glob.glob("data/medium/*.json"):
        _, pts = load_instance(path)
        nn = nearest_neighbour(pts)
        assert tour_length(pts, two_opt(pts, nn)) <= tour_length(pts, nn) + 1e-9
