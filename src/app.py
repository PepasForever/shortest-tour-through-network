import argparse
import time

from .algorithms import ALGORITHMS
from .cost import is_valid_tour, tour_length
from .model import load_instance
from .plot import plot_tour


def solve_instance(instance_path, algorithm_name):
    """Load an instance, run the chosen algorithm, and return all metrics."""
    name, points = load_instance(instance_path)
    start = time.perf_counter()
    tour = ALGORITHMS[algorithm_name](points)
    elapsed = time.perf_counter() - start
    valid = is_valid_tour(points, tour)
    length = tour_length(points, tour)
    return name, points, tour, length, valid, elapsed


def launch_gui():
    """Minimal desktop window: choose file, press Solve, see cost, validity, and plot."""
    import tkinter as tk
    from tkinter import filedialog, messagebox

    root = tk.Tk()
    root.title("TSP - Packet Routing Planning")
    root.geometry("460x260")

    file_var = tk.StringVar(value="data/small/small-square-01.json")
    alg_var = tk.StringVar(value="nn2opt")
    result_var = tk.StringVar(value="Choose an instance file and press Solve.")

    def choose_file():
        path = filedialog.askopenfilename(
            title="Select TSP instance",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
        )
        if path:
            file_var.set(path)

    def on_solve():
        try:
            name, points, tour, length, valid, elapsed = solve_instance(
                file_var.get(), alg_var.get()
            )
        except Exception as exc:
            messagebox.showerror("Error", str(exc))
            return

        tour_preview = str(tour) if len(tour) <= 15 else str(tour[:15])[:-1] + ", ...]"
        result_var.set(
            f"Instance: {name} (n={len(points)})\n"
            f"Algorithm: {alg_var.get()}\n"
            f"Cost (latency): {length:.2f}\n"
            f"Valid solution: {valid}\n"
            f"Time: {elapsed:.4f} s\n"
            f"Tour: {tour_preview}"
        )
        title = f"{name} | {alg_var.get()} | cost={length:.2f} | valid={valid}"
        plot_tour(points, tour, title)

    tk.Label(root, text="Instance JSON file:").pack(anchor="w", padx=12, pady=(12, 2))
    file_frame = tk.Frame(root)
    file_frame.pack(fill="x", padx=12)
    tk.Entry(file_frame, textvariable=file_var).pack(side="left", fill="x", expand=True)
    tk.Button(file_frame, text="Browse...", command=choose_file).pack(side="left", padx=(6, 0))

    alg_frame = tk.Frame(root)
    alg_frame.pack(fill="x", padx=12, pady=10)
    tk.Label(alg_frame, text="Algorithm:").pack(side="left")
    tk.OptionMenu(alg_frame, alg_var, *ALGORITHMS.keys()).pack(side="left", padx=6)
    tk.Button(alg_frame, text="Solve", command=on_solve, width=12).pack(side="right")

    tk.Label(root, textvariable=result_var, justify="left", anchor="nw").pack(
        fill="both", expand=True, padx=12, pady=6
    )
    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description="TSP for packet routing planning")
    parser.add_argument("instance", nargs="?", help="path to a JSON instance (omit for GUI)")
    parser.add_argument("--algorithm", choices=ALGORITHMS, default="nn2opt")
    parser.add_argument("--plot", action="store_true", help="show the tour")
    parser.add_argument("--save-plot", help="save the tour plot to this file")
    args = parser.parse_args()

    if not args.instance:
        launch_gui()
        return

    name, points, tour, length, valid, elapsed = solve_instance(
        args.instance, args.algorithm
    )

    assert valid, "algorithm returned an invalid tour"
    print(f"instance:  {name} (n={len(points)})")
    print(f"algorithm: {args.algorithm}")
    print(f"valid:     {valid}")
    print(f"length:    {length:.2f}")
    print(f"time:      {elapsed:.4f} s")
    print(f"tour:      {tour if len(tour) <= 20 else str(tour[:20])[:-1] + ', ...]'}")
    if args.plot or args.save_plot:
        title = f"{name} | {args.algorithm} | cost={length:.2f} | valid={valid}"
        plot_tour(points, tour, title, args.save_plot)


if __name__ == "__main__":
    main()