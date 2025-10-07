# job.py

import time

class Job:
    _id_counter = 1

    def __init__(self, burst_time, priority=0, arrival_time=None):
        self.id = Job._id_counter
        Job._id_counter += 1

        self.burst_time = burst_time
        self.priority = priority
        self.arrival_time = arrival_time or time.time()

        self.start_time = None
        self.finish_time = None

    # ✅ These two methods are what Worker expects
    def mark_start(self):
        """Record the time the job actually begins."""
        self.start_time = time.time()

    def mark_complete(self):
        """Record the time the job completes."""
        self.finish_time = time.time()

    def wait_time(self):
        if self.start_time is None:
            return 0
        return self.start_time - self.arrival_time

    def turnaround_time(self):
        if self.finish_time is None:
            return 0
        return self.finish_time - self.arrival_time

    def __repr__(self):
        return f"<Job {self.id}: burst={self.burst_time}, priority={self.priority}>"
