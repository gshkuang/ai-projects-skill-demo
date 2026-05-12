import sys
import pytest
from src.main import main


class TestMain:
    def test_no_args_shows_usage(self, capsys):
        sys.argv = ["task-manager"]
        main()
        captured = capsys.readouterr()
        assert "用法:" in captured.out
        assert "add" in captured.out
    
    def test_add_task(self, capsys):
        sys.argv = ["task-manager", "add", "测试任务"]
        main()
        captured = capsys.readouterr()
        assert "已添加任务 #1" in captured.out
        assert "测试任务" in captured.out
    
    def test_add_task_with_spaces(self, capsys):
        sys.argv = ["task-manager", "add", "购买", "牛奶", "和", "面包"]
        main()
        captured = capsys.readouterr()
        assert "购买 牛奶 和 面包" in captured.out
    
    def test_done_task(self, capsys):
        # 先添加任务
        sys.argv = ["task-manager", "add", "待完成任务"]
        main()
        
        # 再完成任务
        sys.argv = ["task-manager", "done", "1"]
        main()
        captured = capsys.readouterr()
        assert "已完成任务 #1" in captured.out
    
    def test_done_nonexistent_task(self, capsys):
        sys.argv = ["task-manager", "done", "999"]
        main()
        captured = capsys.readouterr()
        assert "不存在" in captured.out
    
    def test_done_invalid_id(self, capsys):
        sys.argv = ["task-manager", "done", "abc"]
        main()
        captured = capsys.readouterr()
        assert "必须是数字" in captured.out
    
    def test_list_empty(self, capsys):
        # 重置全局任务管理器
        import src.main
        from src.task_manager import TaskManager
        src.main._manager_instance = TaskManager()
        
        sys.argv = ["task-manager", "list"]
        main()
        captured = capsys.readouterr()
        assert "暂无任务" in captured.out
    
    def test_list_tasks(self, capsys):
        # 添加任务
        sys.argv = ["task-manager", "add", "任务一"]
        main()
        
        sys.argv = ["task-manager", "add", "任务二"]
        main()
        
        # 列出任务
        sys.argv = ["task-manager", "list"]
        main()
        captured = capsys.readouterr()
        assert "任务列表" in captured.out
        assert "任务一" in captured.out
        assert "任务二" in captured.out
    
    def test_list_done_filter(self, capsys):
        # 添加并完成任务
        sys.argv = ["task-manager", "add", "已完成任务"]
        main()
        
        sys.argv = ["task-manager", "done", "1"]
        main()
        
        # 过滤已完成
        sys.argv = ["task-manager", "list", "--done"]
        main()
        captured = capsys.readouterr()
        assert "已完成" in captured.out
        assert "已完成任务" in captured.out
    
    def test_list_todo_filter(self, capsys):
        # 添加任务但不完成
        sys.argv = ["task-manager", "add", "待办任务"]
        main()
        
        # 过滤待办
        sys.argv = ["task-manager", "list", "--todo"]
        main()
        captured = capsys.readouterr()
        assert "待办" in captured.out
        assert "待办任务" in captured.out
    
    def test_unknown_command(self, capsys):
        sys.argv = ["task-manager", "delete"]
        main()
        captured = capsys.readouterr()
        assert "未知命令" in captured.out
