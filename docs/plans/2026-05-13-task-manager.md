# 任务管理器功能实现计划

> **给自动化执行者：** 使用 superpowers-open:executing-plans 按任务逐步执行。步骤使用复选框（`- [ ]`）语法跟踪进度。

**目标：** 实现一个命令行任务管理器，支持添加、完成、列出任务。

**架构：** 单类 `TaskManager` 负责内存存储，自动递增 ID，支持按状态过滤。

**技术栈：** Python 3.13，pytest

---

## 任务 1：核心任务管理器

**文件：**
- 新建：`src/task_manager.py`
- 测试：`tests/test_task_manager.py`

- [x] **步骤 1：编写失败的测试**

```python
def test_add_task(self):
    manager = TaskManager()
    task = manager.add_task("购买杂货")
    
    assert task["id"] == 1
    assert task["title"] == "购买杂货"
    assert task["completed"] is False
```

- [x] **步骤 2：运行测试确认失败**

运行：`python3 -m pytest tests/test_task_manager.py::TestTaskManager::test_add_task -v`
预期：失败，提示 "ModuleNotFoundError: No module named 'src.task_manager'"

- [x] **步骤 3：编写最小实现**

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

- [x] **步骤 4：运行测试确认通过**

运行：`python3 -m pytest tests/test_task_manager.py::TestTaskManager::test_add_task -v`
预期：通过

- [x] **步骤 5：添加剩余测试并实现**

添加的测试：
- `test_add_multiple_tasks` — 验证 ID 自增
- `test_complete_task` — 标记任务完成
- `test_complete_nonexistent_task` — 处理无效任务 ID
- `test_list_tasks` — 按完成状态过滤

添加的实现：
- `complete_task(task_id)` — 返回 True/False
- `list_tasks(completed=None)` — 可选过滤

- [x] **步骤 6：运行全部测试**

运行：`python3 -m pytest tests/test_task_manager.py -v`
预期：5 个全部通过

- [x] **步骤 7：提交**

```bash
git add src/task_manager.py tests/test_task_manager.py
git commit -m "feat: 添加任务管理器（TDD）"
```

## 任务 2：命令行入口

**文件：**
- 新建：`src/main.py`
- 测试：`tests/test_main.py`

- [ ] **步骤 1：编写失败的测试**

```python
def test_cli_add_task(capsys):
    from src.main import main
    import sys
    
    sys.argv = ["task-manager", "add", "测试任务"]
    main()
    
    captured = capsys.readouterr()
    assert "已添加任务" in captured.out
```

- [ ] **步骤 2：运行测试确认失败**

- [ ] **步骤 3：编写最小实现**

```python
import sys
from src.task_manager import TaskManager

def main():
    manager = TaskManager()
    args = sys.argv[1:]
    
    if not args:
        print("用法：task-manager [add|done|list] ...")
        return
    
    command = args[0]
    
    if command == "add" and len(args) > 1:
        title = " ".join(args[1:])
        task = manager.add_task(title)
        print(f"已添加任务 #{task['id']}: {task['title']}")
    
    elif command == "done" and len(args) > 1:
        task_id = int(args[1])
        if manager.complete_task(task_id):
            print(f"已完成任务 #{task_id}")
        else:
            print(f"任务 #{task_id} 不存在")
    
    elif command == "list":
        tasks = manager.list_tasks()
        if not tasks:
            print("暂无任务")
            return
        
        for task in tasks:
            status = "✓" if task["completed"] else "○"
            print(f"{status} #{task['id']}: {task['title']}")
    
    else:
        print("未知命令")

if __name__ == "__main__":
    main()
```

- [ ] **步骤 4：运行测试确认通过**

- [ ] **步骤 5：提交**

```bash
git add src/main.py tests/test_main.py
git commit -m "feat: 添加命令行入口"
```

## 验证

- [ ] 所有测试通过（5/5 + 新增）
- [ ] 无错误或警告
- [ ] 代码遵循 TDD 纪律
