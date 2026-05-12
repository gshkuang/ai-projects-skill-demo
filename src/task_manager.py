class TaskManager:
    def __init__(self):
        self.tasks = []
        self._next_id = 1
    
    def add_task(self, title):
        task = {
            "id": self._next_id,
            "title": title,
            "completed": False
        }
        self.tasks.append(task)
        self._next_id += 1
        return task
    
    def complete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return True
        return False
    
    def list_tasks(self, completed=None):
        if completed is None:
            return self.tasks
        return [t for t in self.tasks if t["completed"] == completed]
