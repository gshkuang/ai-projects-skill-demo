# Superpowers Demo Project

⚡ 使用 Superpowers 工作流开发的示例项目

## 工作流遵循

1. **brainstorming** - 确定需求：简单任务管理器
2. **writing-plans** - 编写实施计划 (`docs/plans/`)
3. **test-driven-development** - RED-GREEN-REFACTOR
4. **verification-before-completion** - 验证所有测试通过

## 项目结构

```
.
├── src/
│   └── task_manager.py      # 核心实现
├── tests/
│   └── test_task_manager.py # 测试文件
├── docs/plans/
│   └── 2026-05-13-task-manager.md  # 实施计划
└── README.md
```

## 运行测试

```bash
python3 -m pytest tests/ -v
```

## TDD 执行记录

| 阶段 | 状态 | 说明 |
|------|------|------|
| RED | ✅ | 测试先写，运行失败（模块不存在） |
| GREEN | ✅ | 最小实现，5/5 测试通过 |
| REFACTOR | - | 当前实现已足够简洁 |

## Git 提交

```
630787b feat: add task manager with TDD
```
