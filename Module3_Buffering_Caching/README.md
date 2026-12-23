
# Module 3: Buffering and Caching Effect on I/O

**Module Owner:** Florence Sab Siebik

## 1. Introduction

This module demonstrates how buffering and caching affect Input/Output (I/O) performance in an Operating System.

The simulator compares different I/O methods to show how buffering and caching can reduce disk operations and improve data access efficiency.

## 2. Objectives

- Understand the meaning of buffering and caching.
- Demonstrate how caching reduces repeated disk reads.
- Demonstrate how buffering groups I/O operations.
- Compare performance with and without buffering and caching.
- Display simulation results using charts.

## 3. Technologies Used

- Python 3
- CSV files
- Matplotlib
- Python Unittest

## 4. Main Features

- Three input datasets.
- User-selectable input files.
- User-controlled buffer size.
- Input validation.
- Four simulation experiments.
- Performance comparison.
- Graphical visualisation.
- Automated unit testing.

## 5. Simulation Experiments

The simulator compares:

1. No buffering or caching.
2. Caching only.
3. Buffering only.
4. Buffering and caching.

## 6. Input Datasets

- input.csv: Contains repeated data blocks.
- test2.csv: Contains unique data blocks.
- test3.csv: Contains another unique-data edge case.

## 7. Project Files

- main.py: Main program.
- io_simulator.py: Simulation calculations and CSV reading.
- visualization.py: Generates performance charts.
- test_module3.py: Automated tests.
- input.csv: First dataset.
- test2.csv: Second dataset.
- test3.csv: Third dataset.

## 8. How to Run the Program

Open the terminal in the project folder.

Run:

```bash
python main.py
```

Select a dataset and enter a positive buffer size.

## 9. How to Run Tests

Run:

```bash
python -m unittest test_module3.py -v
```

Five automated tests are included.

## 10. Generated Charts

The simulator generates:

- disk_reads_chart.png
- io_operations_chart.png

These charts compare disk reads and I/O operations across the four experiments.

## 11. Conclusion

The simulator demonstrates that caching can reduce repeated disk reads when data is requested more than once. Buffering groups disk reads into fewer simulated I/O operations.

Combining buffering and caching can improve the simulated I/O performance, depending on the request pattern and buffer size.


## Simulation Assumptions and Limitations

This project uses a simplified educational model to demonstrate how buffering and caching affect I/O performance.

### Assumptions
- Each data block request represents one access to a data block.
- Caching stores previously accessed data blocks.
- When a requested block is already in the cache, a cache hit occurs.
- Buffering groups disk reads into batches based on the selected buffer size.
- The number of I/O operations is calculated by grouping disk reads into batches.

### Limitations
- The cache has no fixed capacity or eviction policy.
- Buffering is represented using batch calculations rather than actual hardware buffer operations.
- The simulator does not measure real disk access time or hardware performance.
- Results are educational estimates based on the supplied datasets.

## Conclusion

The simulation demonstrates that caching can reduce repeated disk reads, while buffering can reduce the number of I/O operations. Combining both techniques can improve the simulated I/O performance.
