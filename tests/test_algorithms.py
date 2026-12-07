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


def test_edge_case_single_point():
    pts = [{"id": 0, "x": 5, "y": 7}]
    for alg in (brute_force, nearest_neighbour, nn_two_opt):
        tour = alg(pts)
        assert is_valid_tour(pts, tour)
        assert tour_length(pts, tour) == 0.0


def test_edge_case_two_points():
    pts = [{"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 3, "y": 4}]
    for alg in (brute_force, nearest_neighbour, nn_two_opt):
        tour = alg(pts)
        assert is_valid_tour(pts, tour)
        assert abs(tour_length(pts, tour) - 10.0) < 1e-9


def test_edge_case_coincident_points():
    pts = [
        {"id": 0, "x": 0, "y": 0},
        {"id": 1, "x": 3, "y": 4},
        {"id": 2, "x": 3, "y": 4},  # same coordinates as node 1
        {"id": 3, "x": 6, "y": 0},
    ]
    opt = tour_length(pts, brute_force(pts))
    for alg in (nearest_neighbour, nn_two_opt):
        tour = alg(pts)
        assert is_valid_tour(pts, tour)
        assert tour_length(pts, tour) >= opt - 1e-9
    assert abs(tour_length(pts, nn_two_opt(pts)) - opt) < 1e-9