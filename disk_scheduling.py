# Module owner: Agyei Ebenezer Yeboah - 225IT01000105 (Module 2: Disk Scheduling)

def fcfs(requests, head):
    path = [head] + requests
    total = 0
    for i in range(1, len(path)):
        total += abs(path[i] - path[i - 1])
    return path, total

if __name__ == "__main__":
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53
    path, total = fcfs(requests, head)
    print("Path:", path)
    print("Total head movement:", total)