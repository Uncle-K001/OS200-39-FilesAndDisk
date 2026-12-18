# OS200-Group39-FilesAndDisk

Operating Systems group semester project, Valley View University, Fall 2026.
**Option 5: Files and disk.**

| Module | Topic | Owner |
|---|---|---|
| **1** | **File allocation: contiguous, linked, indexed** | **Awande Akuka Moses - 225IT01000101** |
| 2 | Disk scheduling: FCFS, SSTF, SCAN, C-SCAN, LOOK | Agyei Ebenezer Yeboah - 225IT01000105 |
| 3 | Buffering and caching effect on I/O | Florence Sab Siebik - 225IT02000363 |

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

---

## Module 2: Disk Scheduling

**Module owner:** Agyei Ebenezer Yeboah

### Install

Requires Python 3.9 or newer.

    python -m pip install matplotlib pytest

### Run

    python disk_scheduling.py
    python disk_scheduling.py disk_test_1.csv
    python disk_visual.py
    python disk_visual.py --show

Change parameters while running:

    python disk_scheduling.py --head 100 --direction down

Options: `--head` (starting track, default 53), `--max-track` (default 199), `--direction up|down` (for SCAN and LOOK).

### Test

    python -m pytest

Hand-checked answers (head 53): FCFS 640, SSTF 236, SCAN 331, C-SCAN 382, LOOK 299.

### Files

- `disk_scheduling.py`: the 5 algorithms and the comparison table
- `disk_input.py`: loads CSV, JSON and TXT files and reports bad records
- `disk_visual.py`: charts of the head paths and a total comparison bar chart
- `test_disk_scheduling.py`: unit tests
- `disk_test_1.csv`, `disk_test_2.json`: textbook data
- `disk_test_3.txt`: edge case with bad records (-5, 250, abc)

### Notes

- Duplicate requests are removed on purpose.
- C-SCAN always sweeps upward.

---

## AI use

**Module 2 (disk scheduling):** I used Claude (an AI tool) to review my code against the project requirements, to help add the LOOK algorithm, the comparison table, the command-line options and the chart, and to explain how the algorithms work. I checked the results against the hand-worked textbook answers (FCFS 640, SSTF 236, SCAN 331, C-SCAN 382, LOOK 299), ran the unit tests myself, and I can explain every part of the code.

**Module 1 (file allocation):** (Awande should write here how he used AI, or write "No AI tools were used".)