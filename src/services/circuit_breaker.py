class CircuitBreaker:

    def __init__(self):
        self.utilization = 0

    def update(self, utilization):
        self.utilization = utilization

    def allow_processing(self):

        if self.utilization < 70:
            return "NORMAL"

        if self.utilization < 85:
            return "SLOW"

        if self.utilization < 95:
            return "QUEUE"

        return "CRITICAL"