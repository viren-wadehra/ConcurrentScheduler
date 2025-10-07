# metrics.py

import time

class MetricsLogger:
    def __init__(self):
        self.records = []

    def log_start(self, job, worker_id):
        """Log when a job starts."""
        job.mark_start()
        print(f"[INFO] Job {job.id} started on Worker {worker_id} at t={time.time():.2f}")

    def log_completion(self, job, worker_id):
        """Log when a job finishes."""
        job.mark_complete()
        print(f"[INFO] Job {job.id} finished on Worker {worker_id} at t={time.time():.2f} "
              f"(wait={job.wait_time():.2f}, turnaround={job.turnaround_time():.2f})")
        self.records.append(job)

    def summary(self):
        """Summarize all job metrics."""
        if not self.records:
            print("\n[WARNING] No completed jobs to summarize.\n")
            return

        total_wait = sum(job.wait_time() for job in self.records)
        total_turn = sum(job.turnaround_time() for job in self.records)
        n = len(self.records)

        print("\n--- Metrics ---")
        print(f"Average Wait Time: {total_wait / n:.2f}")
        print(f"Average Turnaround: {total_turn / n:.2f}")
        print(f"Total Jobs: {n}")
        print("-----------------\n")
