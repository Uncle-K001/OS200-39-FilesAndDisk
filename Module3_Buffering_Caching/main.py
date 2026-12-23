
# Module: Module 3 - Buffering and Caching Effect on I/O
# Module Owner: Florence Sab Siebik

from io_simulator import simulate_io, load_requests
from visualization import create_chart


def main():
    print("==============================================")
    print(" BUFFERING AND CACHING EFFECT ON I/O SIMULATOR")
    print("==============================================")

    # Select dataset
    print("\nSELECT INPUT DATASET")
    print("1. input.csv")
    print("2. test2.csv")
    print("3. test3.csv")

    choice = input("Choose a dataset (1-3): ")

    if choice == "1":
        filename = "input.csv"
    elif choice == "2":
        filename = "test2.csv"
    elif choice == "3":
        filename = "test3.csv"
    else:
        print("Invalid choice. Using input.csv.")
        filename = "input.csv"

    requests = load_requests(filename)

    print("\nData requests:", requests)

    # Display step-by-step I/O request trace
    print("\nSTEP-BY-STEP I/O REQUEST TRACE")
    print("----------------------------------------------")

    for number, request in enumerate(requests, start=1):
        print(f"Request {number}: Accessing data block {request}")

    # Validate buffer size
    while True:
        try:
            buffer_size = int(
                input("\nEnter buffer size (e.g. 2, 3, or 4): ")
            )

            if buffer_size > 0:
                break
            else:
                print("Buffer size must be greater than zero.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Run four experiments
    experiments = [
        ("No buffering or caching", False, 1),
        ("Caching only", True, 1),
        ("Buffering only", False, buffer_size),
        ("Buffering and caching", True, buffer_size)
    ]

    results_list = []

    print("\nSIMULATION RESULTS")
    print("----------------------------------------------------------------")
    print(
        f"{'Experiment':<30} "
        f"{'Disk Reads':<12} "
        f"{'Cache Hits':<12} "
        f"{'I/O Operations':<15}"
    )
    print("----------------------------------------------------------------")

    for name, cache_enabled, experiment_buffer_size in experiments:

        results = simulate_io(
            requests,
            cache_enabled=cache_enabled,
            buffer_size=experiment_buffer_size
        )

        results_list.append((name, results))

        print(
            f"{name:<30} "
            f"{results['disk_reads']:<12} "
            f"{results['cache_hits']:<12} "
            f"{results['io_operations']:<15}"
        )

    print("----------------------------------------------------------------")

    # Compare baseline with buffering and caching
    baseline = results_list[0][1]
    combined = results_list[3][1]

    disk_reads_saved = (
        baseline["disk_reads"] - combined["disk_reads"]
    )

    io_operations_saved = (
        baseline["io_operations"] - combined["io_operations"]
    )

    print("\n==============================================")
    print("PERFORMANCE COMPARISON")
    print("==============================================")

    print("Disk reads saved:", disk_reads_saved)
    print("I/O operations saved:", io_operations_saved)

    # Generate charts
    create_chart(results_list)

    print("\nSIMULATION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
