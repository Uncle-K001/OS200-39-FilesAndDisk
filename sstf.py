# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# SSTF (Shortest Seek Time First)
# Disk Scheduling Algorithm

def sstf(requests, head):

    # Make a copy of the requests
    pending = requests.copy()

    # Store the head movement sequence
    sequence = [head]

    # Start counting total movement
    total_movement = 0

    # Continue until all requests are served
    while pending:

        # Find the closest request
        closest = min(pending, key=lambda x: abs(x - head))

        # Calculate head movement
        movement = abs(closest - head)

        # Add movement to total
        total_movement += movement

        # Move the head to the closest request
        head = closest

        # Record the new head position
        sequence.append(head)

        # Remove the completed request
        pending.remove(closest)

    # Return the results
    return sequence, total_movement