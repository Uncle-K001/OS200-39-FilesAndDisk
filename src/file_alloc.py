# Module owner: Awande Akuka Moses
from math import ceil
import json


def load(path):
    with open(path) as f:
        return json.load(f)


class Disk:
    def __init__(self, n):
        self.blocks = [None] * n   # None = free
        self.files = {}            # name -> list of block numbers

    def free_blocks(self):
        return [i for i, b in enumerate(self.blocks) if b is None]

    def largest_run(self):
        best = run = 0
        for b in self.blocks:
            run = run + 1 if b is None else 0
            best = max(best, run)
        return best

    def delete(self, name):
        for i in self.files.pop(name, []):
            self.blocks[i] = None


def place(disk, name, idx):
    for i in idx:
        disk.blocks[i] = name
    disk.files[name] = idx
    return True


def alloc_contiguous(disk, name, need):
    run = 0
    for i, b in enumerate(disk.blocks):
        run = run + 1 if b is None else 0
        if run == need:
            return place(disk, name, list(range(i - need + 1, i + 1)))
    return False   # external fragmentation


def alloc_linked(disk, name, need):
    free = disk.free_blocks()
    if len(free) < need:
        return False
    return place(disk, name, free[:need])


def alloc_indexed(disk, name, need):
    free = disk.free_blocks()
    if len(free) < need + 1:
        return False
    return place(disk, name, free[:need + 1])  # first block = index block


def map_str(disk):
    return "[" + " ".join(b or "." for b in disk.blocks) + "]"


def run(data, allocator):
    disk = Disk(data["disk_blocks"])
    results = []
    for op in data["operations"]:
        if op["op"] == "create":
            need = ceil(op["size_kb"] / data["block_size_kb"])
            ok = allocator(disk, op["name"], need)
            results.append((op["name"], ok))
        else:
            disk.delete(op["name"])
        print(map_str(disk))
    return disk, results

def internal_frag(size_kb, block_kb):
    return ceil(size_kb / block_kb) * block_kb - size_kb


def read_cost(method, n):
    return {"contiguous": 1, "linked": n, "indexed": 2}[method]


if __name__ == "__main__":
    data = load("data/test3.json")
    for name, f in [("contiguous", alloc_contiguous),
                    ("linked", alloc_linked),
                    ("indexed", alloc_indexed)]:
        print("---", name)
        print(run(data, f)[1])
        
        