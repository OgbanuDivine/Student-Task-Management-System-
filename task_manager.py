from task import Task

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description):
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self):
        return [task.to_dict() for task in self.tasks]

    def update_task(self, task_id, title, description, status):
        for task in self.tasks:
            if task.task_id == task_id:
                task.title = title
                task.description = description
                task.status = status
                return task
        return None

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                return True
        return False
