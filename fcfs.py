# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# FCFS (First Come First Served)
# Disk Scheduling Algorithm

def fcfs(requests, head):

    # Add the starting head position
    # to the list of requests
    sequence = [head] + requests

    # Start counting total movement
    total_movement = 0

    # Calculate the distance between positions
    for i in range(len(sequence) - 1):

        movement = abs(sequence[i + 1] - sequence[i])

        total_movement = total_movement + movement

    # Return the results
    return sequence, total_movement
