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


def show_disks(data):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    methods = [("Contiguous", alloc_contiguous),
               ("Linked", alloc_linked),
               ("Indexed", alloc_indexed)]
    colors = {}
    palette = ["tab:blue", "tab:orange", "tab:green", "tab:red",
               "tab:purple", "tab:brown", "tab:pink", "tab:olive"]
    fig, axes = plt.subplots(len(methods), 1, figsize=(10, 5))
    for ax, (title, alloc) in zip(axes, methods):
        disk, _ = run(data, alloc)
        for i, b in enumerate(disk.blocks):
            if b is None:
                color = "lightgrey"
            else:
                if b not in colors:
                    colors[b] = palette[len(colors) % len(palette)]
                color = colors[b]
            ax.add_patch(Rectangle((i, 0), 1, 1, facecolor=color,
                                   edgecolor="black"))
            if b:
                ax.text(i + 0.5, 0.5, b, ha="center", va="center")
        ax.set_xlim(0, len(disk.blocks))
        ax.set_ylim(0, 1)
        ax.set_title(title, fontsize=10)
        ax.axis("off")
    plt.tight_layout()
    plt.show()


def draw_disks(axes, data):
    from matplotlib.patches import Rectangle
    methods = [("Contiguous", alloc_contiguous),
               ("Linked", alloc_linked),
               ("Indexed", alloc_indexed)]
    palette = ["tab:blue", "tab:orange", "tab:green", "tab:red",
               "tab:purple", "tab:brown", "tab:pink", "tab:olive"]
    colors = {}
    for ax, (title, alloc) in zip(axes, methods):
        ax.clear()
        disk, results = run(data, alloc)
        failed = [n for n, ok in results if not ok]
        for i, b in enumerate(disk.blocks):
            if b is None:
                color = "lightgrey"
            else:
                if b not in colors:
                    colors[b] = palette[len(colors) % len(palette)]
                color = colors[b]
            ax.add_patch(Rectangle((i, 0), 1, 1, facecolor=color,
                                   edgecolor="black"))
            if b:
                ax.text(i + 0.5, 0.5, b, ha="center", va="center")
        ax.set_xlim(0, len(disk.blocks))
        ax.set_ylim(0, 1)
        if failed:
            title += "  (failed: " + ", ".join(failed) + ")"
        ax.set_title(title, fontsize=10)
        ax.axis("off")


def interactive_view(data):
    import matplotlib.pyplot as plt
    from matplotlib.widgets import TextBox, Button
    fig, axes = plt.subplots(3, 1, figsize=(10, 6))
    fig.subplots_adjust(bottom=0.25, hspace=0.5)
    state = dict(data)
    draw_disks(axes, state)
    box_disk = TextBox(fig.add_axes([0.2, 0.08, 0.12, 0.06]),
                       "Disk blocks ", initial=str(data["disk_blocks"]))
    box_block = TextBox(fig.add_axes([0.55, 0.08, 0.12, 0.06]),
                        "Block KB ", initial=str(data["block_size_kb"]))
    button = Button(fig.add_axes([0.78, 0.08, 0.14, 0.06]), "Rerun")

    def rerun(event):
        try:
            disk_blocks = int(box_disk.text)
            block_kb = int(box_block.text)
        except ValueError:
            return
        if disk_blocks <= 0 or block_kb <= 0:
            return
        state["disk_blocks"] = disk_blocks
        state["block_size_kb"] = block_kb
        draw_disks(axes, state)
        fig.canvas.draw_idle()

    button.on_clicked(rerun)
    plt.show()
    

if __name__ == "__main__":
    data = load("data/test3.json")
    for name, f in [("contiguous", alloc_contiguous),
                    ("linked", alloc_linked),
                    ("indexed", alloc_indexed)]:
        print("---", name)
        print(run(data, f)[1])
    interactive_view(data)