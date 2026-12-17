 # Module owner: Awande Akuka Moses
from math import ceil
import json

def load(path):
    with open(path) as f:
        return json.load(f)