
# Disk Scheduling Simulator
**Module:** Module 2 - Disk Scheduling Algorithms
**Module Owner:** Florence Sab Siebik

## 1. Project Description

This project is a Disk Scheduling Simulator developed using Python.

It demonstrates how different disk scheduling algorithms organise disk requests and calculate the total movement of the disk head.

The purpose is to compare the performance of different algorithms and identify which one produces the lowest head movement.

## 2. Algorithms Implemented

The simulator implements five disk scheduling algorithms:

1. FCFS (First Come First Served)
2. SSTF (Shortest Seek Time First)
3. SCAN (Elevator Algorithm)
4. C-SCAN (Circular SCAN)
5. LOOK

## 3. Technologies Used

- Python 3
- Visual Studio Code
- CSV files
- Matplotlib
- Python unittest module

## 4. Project Files

- main.py - Runs the main disk scheduling program.
- fcfs.py - Contains the FCFS algorithm.
- sstf.py - Contains the SSTF algorithm.
- scan.py - Contains the SCAN algorithm.
- cscan.py - Contains the C-SCAN algorithm.
- look.py - Contains the LOOK algorithm.
- comparison.py - Compares the five algorithms.
- visualization.py - Displays the comparison bar chart.
- test_module2.py - Contains unit tests.
- input.csv - Main input file.
- test2.csv - Second test input.
- test3.csv - Third test input.

## 5. How to Run the Program

1. Install Python 3.
2. Install Matplotlib using:

   python -m pip install matplotlib

3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the program using:

   python main.py

6. View the results in the terminal and the comparison chart.

## 6. Input Format

The program reads disk information from a CSV file.

Example:

head,50
disk_size,200
direction,right
requests,82,170,43,140,24,16,190

The input contains:
- Starting disk-head position.
- Total disk size.
- Initial direction.
- Disk request queue.

## 7. Testing

The project uses Python's unittest module to test the five algorithms.

To run the tests, use:

python -m unittest test_module2.py

The project includes three input test files and an edge case where the disk head starts at cylinder 0.

## 8. Performance Measurement

The simulator measures the total head movement in cylinders.

It compares the results of all five algorithms and identifies the algorithm with the lowest total head movement.

## 9. Visualisation

Matplotlib is used to display a bar chart showing the total head movement of each algorithm.

This makes it easier to compare their performance.

## 10. Conclusion

The Disk Scheduling Simulator demonstrates how different disk scheduling algorithms handle disk requests.

It helps users understand how the choice of algorithm and changes in disk parameters affect total head movement.
