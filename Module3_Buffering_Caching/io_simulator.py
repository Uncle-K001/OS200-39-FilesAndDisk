# Module: Module 3 - Buffering and Caching Effect on I/O
# Module Owner: Florence Sab Siebik

import csv


def load_requests(filename):
    """Read data block requests from a CSV file."""

    requests = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            requests.append(row["data_block"])

    return requests


def simulate_io(requests, cache_enabled=False, buffer_size=1):
    """Simulate I/O requests with optional caching and buffering."""

    disk_reads = 0
    cache_hits = 0
    cache = set()

    for request in requests:

        if cache_enabled and request in cache:
            cache_hits += 1
            continue

        disk_reads += 1

        if cache_enabled:
            cache.add(request)

    if buffer_size > 1:
        io_operations = (
            disk_reads + buffer_size - 1
        ) // buffer_size
    else:
        io_operations = disk_reads

    return {
        "total_requests": len(requests),
        "disk_reads": disk_reads,
        "cache_hits": cache_hits,
        "io_operations": io_operations
    }
