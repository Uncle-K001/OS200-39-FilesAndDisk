# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

# VISUALIZATION MODULE
# Compare disk scheduling algorithms using a bar chart

import matplotlib.pyplot as plt


def show_chart(results):

    algorithms = list(results.keys())
    movements = list(results.values())

    plt.figure(figsize=(10, 6))

    plt.bar(algorithms, movements)

    plt.title("Disk Scheduling Algorithm Comparison")
    plt.xlabel("Disk Scheduling Algorithms")
    plt.ylabel("Total Head Movement (Cylinders)")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.show()
