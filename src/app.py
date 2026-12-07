import argparse
import time

from .algorithms import ALGORITHMS
from .cost import is_valid_tour, tour_length
from .model import load_instance


def plot_tour(points, tour, title, out=None):
    import matplotlib.pyplot as plt

    xs = [points[i]["x"] for i in tour] + [points[tour[0]]["x"]]
    ys = [points[i]["y"] for i in tour] + [points[tour[0]]["y"]]
    plt.figure(figsize=(6, 6))
    plt.plot(xs, ys, "-o", markersize=4)
    plt.plot(xs[0], ys[0], "rs", label="central server (start)")
    plt.title(title)
    plt.legend()
    if out:
        plt.savefig(out, dpi=150, bbox_inches="tight")
    else:
        plt.show()
    plt.close()


def main():
    parser = argparse.ArgumentParser(description="TSP for packet routing planning")
    parser.add_argument("instance", help="path to a JSON instance")
    parser.add_argument("--algorithm", choices=ALGORITHMS, default="nn2opt")
    parser.add_argument("--plot", action="store_true", help="show the tour")
    parser.add_argument("--save-plot", help="save the tour plot to this file")
    args = parser.parse_args()

    name, points = load_instance(args.instance)
    start = time.perf_counter()
    tour = ALGORITHMS[args.algorithm](points)
    elapsed = time.perf_counter() - start

    assert is_valid_tour(points, tour), "algorithm returned an invalid tour"
    length = tour_length(points, tour)
    print(f"instance:  {name} (n={len(points)})")
    print(f"algorithm: {args.algorithm}")
    print(f"length:    {length:.2f}")
    print(f"time:      {elapsed:.4f} s")
    print(f"tour:      {tour if len(tour) <= 20 else str(tour[:20])[:-1] + ', ...]'}")
    if args.plot or args.save_plot:
        plot_tour(points, tour, f"{name} - {args.algorithm} - {length:.1f}", args.save_plot)


if __name__ == "__main__":
    main()
