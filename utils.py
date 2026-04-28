import heapq

class TaskPriorityQueue:
    def __init__(self):
        self.heap = []

    def add_task(self, priority, task_desc):
        # priority 1 = High, 5 = Low
        # Using a Min-Heap (DSA) to keep the most urgent tasks at the top
        heapq.heappush(self.heap, (priority, task_desc))

    def get_next_task(self):
        return heapq.heappop(self.heap) if self.heap else None