# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# LOOK Disk Scheduling Algorithm

def look(requests, head, direction):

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

    # Move towards the right first
    if direction == "right":

        for request in right:
            sequence.append(request)

        for request in reversed(left):
            sequence.append(request)

    # Move towards the left first
    else:

        for request in reversed(left):
            sequence.append(request)

        for request in right:
            sequence.append(request)

    # Calculate total head movement
    for i in range(len(sequence) - 1):
        total_movement += abs(sequence[i + 1] - sequence[i])

    # Return the results
    return sequence, total_movement