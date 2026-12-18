# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# C-SCAN (Circular SCAN)
# Disk Scheduling Algorithm

def cscan(requests, head, disk_size):

    # Make a copy of the requests
    pending = requests.copy()

    # Store the head movement sequence
    sequence = [head]

    # Start counting total movement
    total_movement = 0

    # Sort requests in ascending order
    pending.sort()

    # Separate requests on both sides of the head
    left = [r for r in pending if r < head]
    right = [r for r in pending if r >= head]

    # Serve requests on the right side
    for request in right:
        sequence.append(request)

    # Move to the end of the disk
    sequence.append(disk_size - 1)

    # Return to the beginning of the disk
    sequence.append(0)

    # Serve requests on the left side
    for request in left:
        sequence.append(request)

    # Calculate total head movement
    for i in range(len(sequence) - 1):
        total_movement += abs(sequence[i + 1] - sequence[i])

    # Return the results
    return sequence, total_movement