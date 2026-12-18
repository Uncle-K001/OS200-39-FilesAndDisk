# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# MAIN PROGRAM
# Disk Scheduling Simulator

from fcfs import fcfs
from sstf import sstf
from scan import scan
from cscan import cscan
from look import look
from comparison import compare_algorithms
import csv
from visualization import show_chart

# Read input data from CSV file
def read_input(filename):

    with open(filename, "r") as file:
        reader = csv.reader(file)

        data = {}

        for row in reader:
            data[row[0]] = row[1:]

    head = int(data["head"][0])
    disk_size = int(data["disk_size"][0])
    direction = data["direction"][0]
    requests = [int(x) for x in data["requests"]]

    return requests, head, disk_size, direction

# Get disk information from CSV file
requests, head, disk_size, direction = read_input("input.csv")

# Run the FCFS algorithm
sequence, movement = fcfs(requests, head)

# Display the results
print("DISK SCHEDULING SIMULATOR")
print("-------------------------")

print("Algorithm: FCFS")

print("Request Queue:", requests)

print("Head Movement:", sequence)

print("Total Head Movement:", movement)

# Run the SSTF algorithm
sstf_sequence, sstf_movement = sstf(requests, head)

print("\nAlgorithm: SSTF")
print("Head Movement:", sstf_sequence)
print("Total Head Movement:", sstf_movement)


scan_sequence, scan_movement = scan(
    requests, head, disk_size, direction
)

print("\nAlgorithm: SCAN")
print("Head Movement:", scan_sequence)
print("Total Head Movement:", scan_movement)

# Run the C-SCAN algorithm
cscan_sequence, cscan_movement = cscan(
    requests, head, disk_size
)

print("\nAlgorithm: C-SCAN")
print("Head Movement:", cscan_sequence)
print("Total Head Movement:", cscan_movement)

# Run the LOOK algorithm
look_direction = "right"

look_sequence, look_movement = look(
    requests, head, look_direction
)

print("\nAlgorithm: LOOK")
print("Head Movement:", look_sequence)
print("Total Head Movement:", look_movement)

# Compare all five algorithms
results, best_algorithm = compare_algorithms(
    requests, head, disk_size, direction
)

print("\nALGORITHM COMPARISON")
print("--------------------")

print("Algorithm\tTotal Head Movement")

for algorithm, movement in results.items():
    print(f"{algorithm}\t\t{movement}cylinders")


print("\nBest Algorithm:", best_algorithm)

# Display comparison chart
show_chart(results)