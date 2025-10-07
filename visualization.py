# visualization.py

import matplotlib.pyplot as plt

def plot_gantt(records, num_workers):
    """Visualize job execution timeline as a Gantt chart."""
    if not records:
        print("[WARNING] No jobs to plot.")
        return

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.set_facecolor("white")

    colors = plt.cm.tab10.colors  # distinct colors for jobs

    for i, job in enumerate(records):
        if job.start_time is None or job.finish_time is None:
            continue

        start = job.start_time
        duration = job.finish_time - job.start_time
        worker_id = (i % num_workers) + 1  # distribute jobs visually across workers

        ax.broken_barh(
            [(start, duration)],
            (worker_id * 10, 9),
            facecolors=colors[i % len(colors)],
            label=f"Job {job.id}"
        )

    ax.set_xlabel("Time")
    ax.set_ylabel("Worker ID")
    ax.set_title("Job Execution Timeline (Gantt Chart)")
    ax.set_yticks([10 * i + 5 for i in range(1, num_workers + 1)])
    ax.set_yticklabels([f"Worker {i}" for i in range(1, num_workers + 1)])
    ax.grid(True, axis='x', linestyle='--', alpha=0.6)
    ax.legend(loc='upper right', bbox_to_anchor=(1.15, 1))

    plt.tight_layout()
    plt.show()
