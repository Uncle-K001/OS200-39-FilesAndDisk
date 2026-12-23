
# Module: Module 3 - Buffering and Caching Effect on I/O
# Module Owner: Florence Sab Siebik

import matplotlib.pyplot as plt


def create_chart(results_list):
    """Create charts comparing the four I/O experiments."""

    experiment_names = [
        name for name, results in results_list
    ]

    disk_reads = [
        results["disk_reads"] for name, results in results_list
    ]

    io_operations = [
        results["io_operations"] for name, results in results_list
    ]

    # Chart 1: Disk reads comparison
    plt.figure(figsize=(10, 5))
    plt.bar(experiment_names, disk_reads)
    plt.title("Disk Reads Comparison")
    plt.xlabel("Simulation Method")
    plt.ylabel("Number of Disk Reads")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig("disk_reads_chart.png")
    plt.show()

    # Chart 2: I/O operations comparison
    plt.figure(figsize=(10, 5))
    plt.bar(experiment_names, io_operations)
    plt.title("I/O Operations Comparison")
    plt.xlabel("Simulation Method")
    plt.ylabel("Number of I/O Operations")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig("io_operations_chart.png")
    plt.show()
