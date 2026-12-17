# Module owner: Agyei Ebenezer Yeboah - 225IT01000105 (Module 2: Disk Scheduling)


def fcfs(requests, head):
    path = [head] + requests
    total = 0
    for i in range(1, len(path)):
        total += abs(path[i] - path[i - 1])
    return path, total


def sstf(requests, head):
    pending = list(requests)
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
    lower = sorted(r for r in requests if r < head)
    upper = sorted(r for r in requests if r >= head)
    path = [head]
    if direction == "up":
        path += upper
        path.append(max_track)
        path += lower[::-1]
    else:
        path += lower[::-1]
        path.append(0)
        path += upper
    total = sum(abs(path[i] - path[i - 1]) for i in range(1, len(path)))
    return path, total


if __name__ == "__main__":
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53

    fcfs_path, fcfs_total = fcfs(requests, head)
    print("FCFS path:", fcfs_path)
    print("FCFS total:", fcfs_total)

    sstf_path, sstf_total = sstf(requests, head)
    print("SSTF path:", sstf_path)
    print("SSTF total:", sstf_total)

    scan_path, scan_total = scan(requests, head)
    print("SCAN path:", scan_path)
    print("SCAN total:", scan_total)