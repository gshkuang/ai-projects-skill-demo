---
name: documentation-guide
description: >
  当需要编写文档、更新 README、写注释、创建 API 文档时使用此技能。
  触发关键词：文档、注释、README、API 文档、说明、docstring。
---

# 文档编写技能（强制）

## 核心原则

> **代码是写给人看的，顺便给机器执行。**
> **文档是写给人看的，顺便记录事实。**

## 文档层次

```
📁 项目级
   └── README.md              # 项目入口，必须存在
   
📁 架构级
   └── docs/architecture.md   # 架构设计
   └── docs/onboarding.md     # 新人上手
   
📁 功能级
   └── docs/plans/*.md        # 实施计划
   └── docs/decisions/*.md    # 技术决策
   
📁 代码级
   └── 代码注释               # 解释为什么
   └── docstring             # 解释是什么
   └── type hint             # 解释类型
```

## README 规范

### 必须包含

```markdown
# 项目名称

> 一句话描述项目做什么

## 简介

- 项目背景
- 核心功能
- 技术栈

## 快速开始

```bash
# 安装
npm install

# 运行
npm start

# 测试
npm test
```

## 项目结构

```
.
├── src/           # 源代码
├── tests/         # 测试
└── docs/          # 文档
```

## 开发指南

参见 [docs/onboarding.md](docs/onboarding.md)

## 贡献指南

1. Fork 项目
2. 创建分支
3. 提交 PR

## 许可证

MIT
```

### 禁止

- ❌ 只有标题和安装说明
- ❌ 过时的信息
- ❌ 复制粘贴的模板
- ❌ 没有快速开始

## 代码注释规范

### 什么时候注释

| 需要注释 | 不需要注释 |
|----------|-----------|
| 复杂的业务逻辑 | 自解释的代码 |
| 容易误解的地方 | 显而易见的操作 |
| 临时解决方案 | 标准库调用 |
| 性能优化点 | 简单赋值 |

### 注释格式

```python
# ✅ 好的注释：解释为什么
# 使用二分查找因为数据已排序
# 如果数据无序，需要改为线性查找
def search(data, target):
    ...

# ❌ 坏的注释：重复代码
# 将 x 设为 1
x = 1

# ✅ 好的注释：解释意图
# 重置计数器，准备下一轮处理
counter = 0
```

### TODO 注释

```python
# TODO: 添加缓存支持（Issue #123）
# FIXME: 临时方案，需要重构
# HACK: 绕过第三方库的 bug，升级后移除
# NOTE: 这里故意不用标准库，因为...
```

## Docstring 规范

### 函数/方法

```python
def add_task(self, title: str) -> dict:
    """
    添加新任务
    
    Args:
        title: 任务标题，不能为空
        
    Returns:
        包含 id、title、completed 的任务字典
        
    Raises:
        ValueError: 标题为空时抛出
        
    Example:
        >>> manager = TaskManager()
        >>> task = manager.add_task("测试任务")
        >>> task["id"]
        1
    """
    ...
```

### 类

```python
class TaskManager:
    """
    任务管理器，支持添加、完成、列出任务
    
    Attributes:
        tasks: 任务列表，每个任务是字典
        _next_id: 下一个任务的 ID
        
    Example:
        >>> manager = TaskManager()
        >>> manager.add_task("任务1")
        >>> len(manager.list_tasks())
        1
    """
    ...
```

### 模块

```python
"""
任务管理器模块

提供任务管理的核心功能，包括：
- 添加任务
- 完成任务
- 列出任务
- 按状态过滤

使用示例：
    from src.task_manager import TaskManager
    
    manager = TaskManager()
    manager.add_task("新任务")
    manager.complete_task(1)
    tasks = manager.list_tasks()
"""
```

## 类型注解

```python
from typing import List, Dict, Optional

def list_tasks(self, completed: Optional[bool] = None) -> List[Dict]:
    """
    列出任务
    
    Args:
        completed: 过滤条件
            - None: 返回所有任务
            - True: 返回已完成任务
            - False: 返回待办任务
            
    Returns:
        任务列表
    """
    ...
```

## 文档更新时机

| 场景 | 需要更新 |
|------|----------|
| 新增功能 | README + API 文档 |
| 修改接口 | 所有引用处 |
| 修复 Bug | 相关注释 |
| 重构代码 | 架构文档 |
| 升级依赖 | 兼容性说明 |

## 检查清单

### README
- [ ] 有项目描述
- [ ] 有快速开始
- [ ] 有项目结构
- [ ] 有开发指南链接
- [ ] 信息是最新的

### 代码注释
- [ ] 复杂逻辑有注释
- [ ] 注释解释为什么，不是是什么
- [ ] TODO 有对应 Issue

### Docstring
- [ ] 公共函数有 docstring
- [ ] 参数有类型注解
- [ ] 返回值有说明
- [ ] 有使用示例

### 架构文档
- [ ] 有架构图
- [ ] 有模块说明
- [ ] 有数据流说明
