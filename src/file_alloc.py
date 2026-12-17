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