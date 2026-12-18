# Module 2: Disk Scheduling input loader for CSV, JSON, and TXT
# Module owner: Agyei Ebenezer Yeboah - 225IT01000105
import csv
import json
import os


def parse_dataset(file_path, max_track=199, strict=False):
    """
    Read head and requests from .csv, .json, or .txt.
    Returns: (head, requests, issues)
    If strict=True, raises ValueError on any bad record.
    """
    ext = os.path.splitext(file_path.lower())[1]  # e.g. ".json"
    head = 53             # default starting position
    raw_requests = []     # everything we read, not yet checked
    issues = []           # list of problems found

    # ---------- STEP 1: READ THE FILE ----------
    if ext == ".json":
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):            # {"head": 50, "requests": [...]}
            head = data.get("head", 53)
            max_track = data.get("max_track", max_track)
            raw_requests = data.get("requests", [])
        elif isinstance(data, list):          # [50, 82, 170, ...]
            head = data[0] if data else 53
            raw_requests = data[1:] if len(data) > 1 else []
        else:
            raise ValueError("Unsupported JSON structure")

    elif ext == ".csv":
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if not row or not row[0].strip():
                    continue                  # skip blank lines
                first = row[0].strip().lower()
                if first == "head":           # row like: head,50
                    try:
                        head = int(row[1])
                    except (IndexError, ValueError):
                        issues.append(f"Invalid head value: {row}")
                elif first == "requests":     # row like: requests,82,170,43
                    for item in row[1:]:
                        if item.strip():
                            raw_requests.append(item.strip())
                else:                         # plain row of numbers
                    raw_requests.extend(x.strip() for x in row if x.strip())

    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue                  # skip blanks and comments
                # turn "head = 50" or "requests 1,2,3" into plain words
                parts = line.replace(",", " ").replace("=", " ").split()
                key = parts[0].lower()
                if key == "head":
                    try:
                        head = int(parts[1])
                    except (IndexError, ValueError):
                        issues.append(f"Invalid head line: {line}")
                elif key == "requests":
                    raw_requests.extend(parts[1:])
                else:
                    raw_requests.extend(parts)
    else:
        raise ValueError("Input file must be .csv, .json, or .txt")

    # ---------- STEP 2: CHECK THE HEAD ----------
    try:
        head = int(head)
    except (ValueError, TypeError):
        issues.append(f"Non-integer head: {head}")
        if strict:
            raise ValueError(issues[-1])
        head = 53                             # fall back to default
    else:
        if head < 0 or head > max_track:
            issues.append(f"Head {head} out of range 0..{max_track}")
            if strict:
                raise ValueError(issues[-1])

    # ---------- STEP 3: CHECK THE REQUESTS ----------
    valid_requests = []
    for item in raw_requests:
        try:
            r = int(item)
        except (ValueError, TypeError):
            issues.append(f"Invalid non-integer request ignored: {item}")
            if strict:
                raise ValueError(issues[-1])
            continue                          # skip this one, go to next

        if r < 0 or r > max_track:
            issues.append(f"Out-of-range request ignored: {r}")
            if strict:
                raise ValueError(issues[-1])
        else:
            valid_requests.append(r)

    return head, valid_requests, issues


if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "test.json"
    head, requests, issues = parse_dataset(path)
    print("Head:", head)
    print("Requests:", requests)
    print("Issues:", issues)