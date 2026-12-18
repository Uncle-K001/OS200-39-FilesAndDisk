# Module 2: Visual display of disk scheduling algorithms
# Module owner: Agyei Ebenezer Yeboah - 225IT01000105
#
# Draws the head path of FCFS, SSTF, SCAN, C-SCAN and LOOK, plus a bar chart
# comparing total head movement. Parameters can be changed from the command line:
#   python disk_visual.py                      (default textbook data, saves PNG)
#   python disk_visual.py --head 100 --show    (change head, open a window)
#   python disk_visual.py disk_test_1.csv --direction down

import argparse
import sys

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib is not installed. Run: python -m pip install matplotlib")
    sys.exit(1)

from disk_scheduling import fcfs, sstf, scan, cscan, look, check_head
from disk_input import parse_dataset


def plot_all(requests, head=53, max_track=199, direction="up",
             save_path="disk_scheduling_chart.png", show=False):
    check_head(head, max_track)
    results = [
        ("FCFS", *fcfs(requests, head, max_track)),
        ("SSTF", *sstf(requests, head, max_track)),
        ("SCAN", *scan(requests, head, max_track, direction)),
        ("C-SCAN", *cscan(requests, head, max_track)),
        ("LOOK", *look(requests, head, max_track, direction)),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    axes = axes.flatten()

    # One head-path panel per algorithm
    for ax, (name, path, total) in zip(axes, results):
        ax.plot(range(len(path)), path, marker="o")
        ax.set_title(f"{name}  (total = {total})")
        ax.set_xlabel("Service order")
        ax.set_ylabel("Track number")
        ax.set_ylim(-5, max_track + 5)
        ax.grid(True, linestyle="--", alpha=0.5)

    # Last panel: comparison bar chart
    ax = axes[5]
    names = [r[0] for r in results]
    totals = [r[2] for r in results]
    bars = ax.bar(names, totals)
    best = min(totals)
    for bar, t in zip(bars, totals):
        if t == best:
            bar.set_edgecolor("black")
            bar.set_linewidth(2)
        ax.text(bar.get_x() + bar.get_width() / 2, t, str(t),
                ha="center", va="bottom")
    ax.set_title("Total head movement (lowest outlined)")
    ax.set_ylabel("Tracks moved")

    fig.suptitle(f"Disk scheduling: head = {head}, direction = {direction}, "
                 f"requests = {len(requests)}")
    plt.tight_layout()
    plt.savefig(save_path, dpi=120)
    print(f"Chart saved to: {save_path}")
    if show:
        plt.show()
    plt.close(fig)


def build_parser():
    p = argparse.ArgumentParser(description="Visualise disk scheduling algorithms.")
    p.add_argument("dataset", nargs="?", default=None,
                   help="optional input file (.csv, .json or .txt)")
    p.add_argument("--head", type=int, default=None, help="initial head position")
    p.add_argument("--max-track", type=int, default=199, help="highest track (default 199)")
    p.add_argument("--direction", choices=["up", "down"], default="up")
    p.add_argument("--save", default="disk_scheduling_chart.png", help="output PNG name")
    p.add_argument("--show", action="store_true", help="also open a chart window")
    return p


if __name__ == "__main__":
    args = build_parser().parse_args()
    if args.dataset:
        file_head, requests, issues = parse_dataset(args.dataset)
        for issue in issues:
            print("Input issue:", issue)
        head = args.head if args.head is not None else file_head
    else:
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        head = args.head if args.head is not None else 53

    try:
        plot_all(requests, head, args.max_track, args.direction, args.save, args.show)
    except ValueError as err:
        print("Error:", err)
        sys.exit(1)