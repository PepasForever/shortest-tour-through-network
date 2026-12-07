"""Loading a problem instance from a JSON file."""
import json


def load_instance(path):
    """Return (name, points). Each point is {"id": i, "x": ..., "y": ...}.

    Ids must be 0..n-1 in order, so that a tour is a permutation of range(n).
    """
    with open(path) as f:
        data = json.load(f)
    points = data["points"]
    if [p["id"] for p in points] != list(range(len(points))):
        raise ValueError("point ids must be 0..n-1 in order")
    return data.get("name", path), points
