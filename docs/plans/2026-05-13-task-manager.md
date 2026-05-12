# Task Manager Implementation Plan

> **For agentic workers:** Use superpowers-open:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a simple task manager with add, complete, and list operations.

**Architecture:** Single class `TaskManager` with in-memory storage. Auto-incrementing IDs. Filterable list views.

**Tech Stack:** Python 3.13, pytest

---

## Task 1: Core Task Manager

**Files:**
- Create: `src/task_manager.py`
- Test: `tests/test_task_manager.py`

- [x] **Step 1: Write the failing test**

```python
def test_add_task(self):
    manager = TaskManager()
    task = manager.add_task("Buy groceries")
    
    assert task["id"] == 1
    assert task["title"] == "Buy groceries"
    assert task["completed"] is False
```

- [x] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest tests/test_task_manager.py::TestTaskManager::test_add_task -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'src.task_manager'"

- [x] **Step 3: Write minimal implementation**

```python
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
```

- [x] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest tests/test_task_manager.py::TestTaskManager::test_add_task -v`
Expected: PASS

- [x] **Step 5: Add remaining tests and implement**

Tests added:
- `test_add_multiple_tasks` - verify auto-increment IDs
- `test_complete_task` - mark task as completed
- `test_complete_nonexistent_task` - handle invalid task ID
- `test_list_tasks` - filter by completed status

Implementation added:
- `complete_task(task_id)` - returns True/False
- `list_tasks(completed=None)` - optional filter

- [x] **Step 6: Run all tests**

Run: `python3 -m pytest tests/test_task_manager.py -v`
Expected: 5 passed

- [x] **Step 7: Commit**

```bash
git add src/task_manager.py tests/test_task_manager.py
git commit -m "feat: add task manager with TDD"
```

## Verification

- [x] All tests pass (5/5)
- [x] No errors or warnings
- [x] Code follows TDD discipline
