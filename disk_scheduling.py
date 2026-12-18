# Module 2: Disk Scheduling (FCFS, SSTF, SCAN, C-SCAN, LOOK)
# Module owner: Agyei Ebenezer Yeboah - 225IT01000105
import argparse
import sys

from disk_input import parse_dataset


def clean_requests(requests, max_track=199):
    """Remove duplicates and validate range 0..max_track."""
    cleaned = []
    seen = set()
    for r in requests:
        r = int(r)
        if r < 0 or r > max_track:
            raise ValueError(f"Request {r} out of range 0..{max_track}")
        if r not in seen:
            seen.add(r)
            cleaned.append(r)
    return cleaned


def check_head(head, max_track):
    """Make sure the starting head position is a valid track."""
    if head < 0 or head > max_track:
        raise ValueError(f"Head {head} out of range 0..{max_track}")


def path_total(path):
    """Total head movement along a path."""
    return sum(abs(path[i] - path[i - 1]) for i in range(1, len(path)))


def fcfs(requests, head, max_track=199):
    reqs = clean_requests(requests, max_track)
    path = [head] + reqs
    return path, path_total(path)


def sstf(requests, head, max_track=199):
    pending = clean_requests(requests, max_track)
    path = [head]
    total = 0
    current = head
    while pending:
        nearest = min(pending, key=lambda r: abs(r - current))
        total += abs(nearest - current)
        current = nearest
        path.append(nearest)
        pending.remove(nearest)
    return path, total


def scan(requests, head, max_track=199, direction="up"):
    reqs = clean_requests(requests, max_track)
    if not reqs:
        return [head], 0

    lower = sorted(r for r in reqs if r < head)
    upper = sorted(r for r in reqs if r > head)  # request at head is served at once
    path = [head]

    if direction == "up":
        path += upper
        if path[-1] != max_track:
            path.append(max_track)
        path += lower[::-1]
    else:
        path += lower[::-1]
        if path[-1] != 0:
            path.append(0)
        path += upper

    return path, path_total(path)


def cscan(requests, head, max_track=199, count_return=True):
    reqs = clean_requests(requests, max_track)
    if not reqs:
        return [head], 0

    lower = sorted(r for r in reqs if r < head)
    upper = sorted(r for r in reqs if r > head)
    path = [head] + upper

    if lower:  # only sweep to the end and wrap around if something is left behind
        if path[-1] != max_track:
            path.append(max_track)
        path.append(0)
        path += lower

    total = 0
    for i in range(1, len(path)):
        if not count_return and path[i - 1] == max_track and path[i] == 0:
            continue
        total += abs(path[i] - path[i - 1])
    return path, total


def look(requests, head, max_track=199, direction="up"):
    """LOOK: like SCAN, but reverses at the last request instead of the disk end."""
    reqs = clean_requests(requests, max_track)
    if not reqs:
        return [head], 0

    lower = sorted(r for r in reqs if r < head)
    upper = sorted(r for r in reqs if r > head)

    if direction == "up":
        path = [head] + upper + lower[::-1]
    else:
        path = [head] + lower[::-1] + upper

    return path, path_total(path)


def print_algorithm(name, path, total, num_requests, fairness_note):
    avg = round(total / num_requests, 2) if num_requests else 0.0
    print(f"\n=== {name} ===")
    print("Request sequence:", path)
    print("Algorithm name:", name)
    print("Total head movement:", total)
    print("Average seek length:", avg)
    print("Fairness/behaviour:", fairness_note)


def run_all(requests, head=53, max_track=199, direction="up"):
    check_head(head, max_track)
    reqs = clean_requests(requests, max_track)
    n = len(reqs)

    print(f"Head = {head}, max track = {max_track}, direction = {direction}")
    print(f"Requests (duplicates removed): {reqs}")

    fcfs_path, fcfs_total = fcfs(reqs, head, max_track)
    print_algorithm(
        "FCFS", fcfs_path, fcfs_total, n,
        "Simple and starvation-free, but high total seek length; order depends on arrival."
    )

    sstf_path, sstf_total = sstf(reqs, head, max_track)
    print_algorithm(
        "SSTF", sstf_path, sstf_total, n,
        "Lowest short-term seek, but can starve far-away requests."
    )

    scan_path, scan_total = scan(reqs, head, max_track, direction)
    print_algorithm(
        "SCAN", scan_path, scan_total, n,
        "Sweeps in one direction and reverses; more balanced waiting time than SSTF."
    )

    cscan_path, cscan_total = cscan(reqs, head, max_track)
    print_algorithm(
        "C-SCAN", cscan_path, cscan_total, n,
        "Only services requests while moving one way, then returns; more uniform wait time."
    )

    _, cscan_no_ret = cscan(reqs, head, max_track, count_return=False)
    print(f"C-SCAN total (excluding {max_track}->0 return jump):", cscan_no_ret)

    look_path, look_total = look(reqs, head, max_track, direction)
    print_algorithm(
        "LOOK", look_path, look_total, n,
        "Like SCAN but turns around at the last request, so it skips useless travel to the disk end."
    )

    # ---- Comparison table ----
    results = [
        ("FCFS", fcfs_total),
        ("SSTF", sstf_total),
        ("SCAN", scan_total),
        ("C-SCAN", cscan_total),
        ("LOOK", look_total),
    ]
    best = min(total for _, total in results)

    print("\n=== COMPARISON TABLE ===")
    print("%-8s %-15s %-12s %s" % ("Algo", "Total movement", "Avg seek", "Best?"))
    print("-" * 44)
    for name, total in results:
        avg = total / n if n else 0.0
        mark = "<-- lowest" if total == best else ""
        print("%-8s %-15d %-12.2f %s" % (name, total, avg, mark))

    return results


def build_parser():
    parser = argparse.ArgumentParser(
        description="Disk scheduling simulator: FCFS, SSTF, SCAN, C-SCAN, LOOK."
    )
    parser.add_argument("dataset", nargs="?", default=None,
                        help="optional input file (head and requests are read from it)")
    parser.add_argument("--head", type=int, default=None,
                        help="initial head position (default 53, or the value in the file)")
    parser.add_argument("--max-track", type=int, default=199,
                        help="highest track number (default 199)")
    parser.add_argument("--direction", choices=["up", "down"], default="up",
                        help="starting direction for SCAN and LOOK (default up)")
    return parser


if __name__ == "__main__":
    args = build_parser().parse_args()

    if args.dataset:
        # e.g. python disk_scheduling.py bad_dataset.txt --head 100
        file_head, requests, issues = parse_dataset(args.dataset)
        if issues:
            print("Issues found in input file:")
            for issue in issues:
                print("  -", issue)
        head = args.head if args.head is not None else file_head
    else:
        # Default hand-checked dataset
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        head = args.head if args.head is not None else 53

    try:
        run_all(requests, head, args.max_track, args.direction)
    except ValueError as err:
        print("Error:", err)
        sys.exit(1)