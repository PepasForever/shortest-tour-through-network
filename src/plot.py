import matplotlib.pyplot as plt


def plot_tour(points, tour, title="", out=None):
    """Draw the closed tour with node IDs start marker and equal aspect ratio."""
    if not tour:
        return

    closed = tour + tour[:1]
    xs = [points[i]["x"] for i in closed]
    ys = [points[i]["y"] for i in closed]

    plt.figure(figsize=(6, 6))
    plt.plot(xs, ys, "-o", markersize=5)
    plt.plot(xs[0], ys[0], "rs", markersize=9, label="central server (start)")

    for p in points:
        plt.annotate(
            str(p["id"]),
            (p["x"], p["y"]),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=8,
        )

    plt.title(title)
    plt.axis("equal")
    plt.legend()

    if out:
        plt.savefig(out, dpi=150, bbox_inches="tight")
    else:
        plt.show()
    plt.close()