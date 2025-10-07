import heapq
from queue import Queue
from job import Job


class Scheduler:
    def __init__(self, jobs, policy="fifo"):
        self.jobs = jobs
        self.policy = policy
        self.queue = self._init_queue()

    def _init_queue(self):
        if self.policy == "fifo":
            q = Queue()
            for job in self.jobs:
                q.put(job)
            return q
        elif self.policy in ["priority", "sjf"]:
            # heap queue with tuple (key, job)
            heap = []
            for job in self.jobs:
                key = job.priority if self.policy == "priority" else job.burst_time
                heapq.heappush(heap, (key, job))
            return heap
        else:
            raise ValueError("Unknown policy")

    def get_next_job(self):
        if self.policy == "fifo":
            if not self.queue.empty():
                return self.queue.get()
        elif self.policy in ["priority", "sjf"]:
            if self.queue:
                return heapq.heappop(self.queue)[1]
        return None

    def has_jobs(self):
        if self.policy == "fifo":
            return not self.queue.empty()
        elif self.policy in ["priority", "sjf"]:
            return len(self.queue) > 0
