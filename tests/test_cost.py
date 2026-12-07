from src.cost import is_valid_tour, tour_length

POINTS = [{"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 3, "y": 4},
          {"id": 2, "x": 6, "y": 0}, {"id": 3, "x": 3, "y": -2}]

SQUARE = [{"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 10, "y": 10},
          {"id": 2, "x": 10, "y": 0}, {"id": 3, "x": 0, "y": 10}]


def test_known_tour():
    # 5 + 5 + sqrt(13) + sqrt(13) = 17.2111
    assert abs(tour_length(POINTS, [0, 1, 2, 3]) - 17.2111) < 0.001


def test_square_perimeter():
    assert abs(tour_length(SQUARE, [0, 2, 1, 3]) - 40) < 1e-9


def test_crossing_tour_is_longer():
    assert tour_length(SQUARE, [0, 1, 2, 3]) > 40


def test_return_edge_is_counted():
    two = [{"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 3, "y": 4}]
    assert tour_length(two, [0, 1]) == 10  # there and back


def test_invalid_tour():
    assert not is_valid_tour(POINTS, [0, 1, 1, 3])
    assert not is_valid_tour(POINTS, [0, 1, 2])
    assert is_valid_tour(POINTS, [2, 0, 3, 1])
