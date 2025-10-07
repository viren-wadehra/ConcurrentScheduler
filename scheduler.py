import csv
import argparse
from job import Job
from scheduler_core import Scheduler
from worker import Worker
from metrics import MetricsLogger
from visualization import plot_gantt


def read_jobs_from_csv(file_path):
    jobs = []
    with open(file_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            jobs.append(Job(int(row["JobID"]), int(row["BurstTime"]), int(row["Priority"])))
    return jobs
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", default="fifo", choices=["fifo", "priority", "sjf"])
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--input", default="jobs.csv")
    args = parser.parse_args()

    jobs = read_jobs_from_csv(args.input)
    scheduler = Scheduler(jobs, policy=args.policy)
    metrics_logger = MetricsLogger()

    workers = [Worker(i + 1, scheduler, metrics_logger) for i in range(args.workers)]
    for w in workers: w.start()
    for w in workers: w.join()

    metrics_logger.summary()
    plot_gantt(metrics_logger.records, args.workers)


if __name__ == "__main__":
    main()
