import threading
import time

class Worker(threading.Thread):
    def __init__(self, worker_id, scheduler, metrics_logger):
        super().__init__()
        self.worker_id = worker_id
        self.scheduler = scheduler
        self.metrics_logger = metrics_logger

    def run(self):
        while self.scheduler.has_jobs():
            job = self.scheduler.get_next_job()
            if job:
                job.mark_start()
                self.metrics_logger.log_start(job, self.worker_id)
                time.sleep(job.burst_time)  # Simulate execution
                job.mark_complete()
                self.metrics_logger.log_completion(job, self.worker_id)
