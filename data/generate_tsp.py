"""Creates the test instances. Run from the project root:  python data/generate_tsp.py
Fixed seeds: the same command always creates exactly the same data."""
import json
import random


def generate(n, size, seed):
    rng = random.Random(seed)
    points = [{"id": i, "x": rng.randint(0, size), "y": rng.randint(0, size)} for i in range(n)]
    return {"name": f"tsp-n{n}-s{seed}", "points": points}


def save(instance, path):
    with open(path, "w") as f:
        json.dump(instance, f, indent=2)


# Small: 3 instances for correctness (n <= 10, brute force can check them).
save({"name": "small-square-01", "points": [
    {"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 10, "y": 10},
    {"id": 2, "x": 10, "y": 0}, {"id": 3, "x": 0, "y": 10}]},
    "data/small/small-square-01.json")          # optimum = 40, known by hand
save({"name": "small-network-02", "points": [
    {"id": 0, "x": 0, "y": 0}, {"id": 1, "x": 3, "y": 4},
    {"id": 2, "x": 6, "y": 0}, {"id": 3, "x": 3, "y": -2}]},
    "data/small/small-network-02.json")
save(generate(8, 100, seed=1), "data/small/tsp-n8.json")

# Medium: 3 instances for experiments (too big for brute force).
for n in (50, 100, 200):
    save(generate(n, size=1000, seed=42), f"data/medium/tsp-n{n}.json")
