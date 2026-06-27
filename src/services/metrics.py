class Metrics:

    def __init__(self):
        self.calls_processed = 0
        self.llm_requests = 0
        self.failed_tasks = 0

    def call_completed(self):
        self.calls_processed += 1

    def llm_used(self):
        self.llm_requests += 1

    def task_failed(self):
        self.failed_tasks += 1

    def snapshot(self):
        return {
            "calls": self.calls_processed,
            "llm_requests": self.llm_requests,
            "failed_tasks": self.failed_tasks,
        }


metrics = Metrics()