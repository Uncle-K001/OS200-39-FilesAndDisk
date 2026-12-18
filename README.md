# OS200-39-FilesAndDisk

## Module 1: File Allocation

**Module owner:** Awande Akuka Moses

Simulates three ways of storing files on a disk: contiguous, linked and indexed.
For each method it shows the disk block map after every operation, which files
failed (for example because of external fragmentation), and a coloured chart.

### Install

    py -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt

### Run

    .venv\Scripts\python.exe src/file_alloc.py

A chart opens with boxes for **Disk blocks** and **Block KB**. Change a value and
click **Rerun** to see the result change.

To use another input file, change `data/test3.json` at the bottom of
`src/file_alloc.py` to `data/test1.json` or `data/test2.json`.

### Test

    .venv\Scripts\python.exe -m unittest tests.test_file_alloc -v

### Input files
- `data/test1.json`: simple case, everything fits.
- `data/test2.json`: mixed creates and deletes.
- `data/test3.json`: edge case. After deleting A and C there are enough free
  blocks in total, but no run of 5, so contiguous fails on E while linked and
  indexed succeed.

### Metrics
- Internal fragmentation: `ceil(size / block) * block - size`
- Reads to reach block n: contiguous = 1, linked = n, indexed = 2