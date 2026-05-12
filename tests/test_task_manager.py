import pytest
from src.task_manager import TaskManager


class TestTaskManager:
    def test_add_task(self):
        manager = TaskManager()
        task = manager.add_task("Buy groceries")
        
        assert task["id"] == 1
        assert task["title"] == "Buy groceries"
        assert task["completed"] is False
    
    def test_add_multiple_tasks(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        
        assert task1["id"] == 1
        assert task2["id"] == 2
    
    def test_complete_task(self):
        manager = TaskManager()
        task = manager.add_task("Complete me")
        
        result = manager.complete_task(1)
        
        assert result is True
        assert task["completed"] is True
    
    def test_complete_nonexistent_task(self):
        manager = TaskManager()
        
        result = manager.complete_task(999)
        
        assert result is False
    
    def test_list_tasks(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.complete_task(1)
        
        all_tasks = manager.list_tasks()
        pending_tasks = manager.list_tasks(completed=False)
        completed_tasks = manager.list_tasks(completed=True)
        
        assert len(all_tasks) == 2
        assert len(pending_tasks) == 1
        assert len(completed_tasks) == 1
