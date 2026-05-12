import sys
from src.task_manager import TaskManager

# 全局任务管理器实例（保持数据在多次调用间持久）
_manager_instance = None


def _get_manager():
    """获取或创建任务管理器实例"""
    global _manager_instance
    if _manager_instance is None:
        _manager_instance = TaskManager()
    return _manager_instance


def main():
    """任务管理器命令行入口"""
    manager = _get_manager()
    args = sys.argv[1:]
    
    if not args:
        print("用法: task-manager [add|done|list] ...")
        print("")
        print("  add <标题>    添加新任务")
        print("  done <id>     完成任务")
        print("  list          列出所有任务")
        print("  list --done   列出已完成任务")
        print("  list --todo   列出待办任务")
        return
    
    command = args[0]
    
    if command == "add" and len(args) > 1:
        title = " ".join(args[1:])
        task = manager.add_task(title)
        print(f"✓ 已添加任务 #{task['id']}: {task['title']}")
    
    elif command == "done" and len(args) > 1:
        try:
            task_id = int(args[1])
            if manager.complete_task(task_id):
                print(f"✓ 已完成任务 #{task_id}")
            else:
                print(f"✗ 任务 #{task_id} 不存在")
        except ValueError:
            print("✗ 任务ID必须是数字")
    
    elif command == "list":
        completed = None
        if len(args) > 1:
            if args[1] == "--done":
                completed = True
            elif args[1] == "--todo":
                completed = False
        
        tasks = manager.list_tasks(completed)
        
        if not tasks:
            filter_text = ""
            if completed is True:
                filter_text = "已完成"
            elif completed is False:
                filter_text = "待办"
            print(f"暂无{filter_text}任务")
            return
        
        filter_text = ""
        if completed is True:
            filter_text = " [已完成]"
        elif completed is False:
            filter_text = " [待办]"
        
        print(f"任务列表{filter_text}:")
        print("-" * 40)
        for task in tasks:
            status = "✓" if task["completed"] else "○"
            print(f"  {status} #{task['id']}: {task['title']}")
    
    else:
        print(f"✗ 未知命令: {command}")
        print("使用 'task-manager' 查看用法")


if __name__ == "__main__":
    main()
