# Superpowers 集成指南

> 如何让 superpowers-demo 项目使用系统安装的 Superpowers 技能

## 集成方式

### 方式一：符号链接（已配置）

```bash
# 项目目录
superpowers-demo/
└── .openclaw/
    └── skills/
        └── superpowers-openclaw -> ~/.qclaw/skills/superpowers-openclaw
```

**作用**：让 OpenClaw 在扫描项目时，自动发现系统技能。

### 方式二：项目 SKILL.md（已配置）

```yaml
---
superpowers: enabled
description: >
  本项目启用 Superpowers 工作流。
  自动加载 superpowers-openclaw 技能集合。
---
```

**作用**：声明项目启用 Superpowers，OpenClaw 会自动加载相关技能。

### 方式三：技能扩展（已配置）

```
superpowers-demo/
└── skills/                    # 项目自定义技能
    ├── tdd.md                 # 扩展系统 TDD 技能
    ├── code-review.md         # 扩展系统审查技能
    ├── refactoring.md         # 新增重构技能
    ├── debugging.md           # 新增调试技能
    ├── git-workflow.md        # 新增 Git 技能
    └── documentation.md       # 新增文档技能
```

**作用**：系统技能提供框架，项目技能提供具体实践。

## 使用示例

### 示例 1：自动触发

```
用户：我要添加一个删除任务的功能

OpenClaw 思考：
1. 检测到 "添加" + "功能" → 匹配 brainstorming
2. 加载 brainstorming → 引导设计
3. 设计完成后 → 加载 writing-plans
4. 计划完成后 → 加载 test-driven-development
5. 按 TDD 流程开发

输出：
"我将使用 Superpowers 工作流来开发这个功能。

**阶段 1：设计**（brainstorming）
- 需求：添加删除任务功能
- 接口：delete_task(task_id) -> bool
- 边界：任务不存在时返回 False

**阶段 2：计划**（writing-plans）
- 任务 1：编写删除功能测试
- 任务 2：实现 delete_task 方法
- 任务 3：添加命令行支持

**阶段 3：TDD 开发**（test-driven-development）
- [ ] RED：编写失败测试
- [ ] GREEN：编写实现
- [ ] REFACTOR：清理代码

开始执行..."
```

### 示例 2：显式引用

```
用户：使用 superpowers-open:systematic-debugging 来排查这个问题

OpenClaw：
"我将使用系统调试技能。

**阶段 1：根因调查**
- 复现步骤：...
- 错误信息：...

**阶段 2：模式分析**
- 最近变更：...
- 问题范围：...

..."
```

### 示例 3：计划中引用

```markdown
# 删除功能实现计划

> **REQUIRED:** Use superpowers-open:test-driven-development

## 任务 1：核心功能

- [ ] **步骤 1：编写失败测试**

```python
def test_delete_task():
    manager = TaskManager()
    manager.add_task("待删除")
    result = manager.delete_task(1)
    assert result is True
    assert len(manager.list_tasks()) == 0
```

- [ ] **步骤 2：运行确认失败**
- [ ] **步骤 3：编写实现**
- [ ] **步骤 4：运行确认通过**
```

## 验证技能加载

### 方法 1：查看项目结构

```bash
cd superpowers-demo
ls -la .openclaw/skills/
# 应该看到 superpowers-openclaw -> ~/.qclaw/skills/superpowers-openclaw
```

### 方法 2：检查 SKILL.md

```bash
cat SKILL.md
# 应该看到 superpowers: enabled
```

### 方法 3：测试触发

```
用户：我要重构这段代码

预期输出：
"我将使用 refactoring 技能来指导重构..."

如果未触发，检查：
1. .openclaw/skills/ 链接是否存在
2. SKILL.md 是否配置正确
3. OpenClaw 是否扫描到技能
```

## 技能加载顺序

```
1. 系统扫描 ~/.qclaw/skills/ → 发现 superpowers-openclaw
2. 项目扫描 .openclaw/skills/ → 通过链接发现系统技能
3. 项目扫描 skills/ → 发现项目自定义技能
4. 合并所有技能 → 形成完整技能集
5. 根据场景匹配 → 加载对应技能
```

## 技能优先级

```
用户显式指令 > 项目 SKILL.md 配置 > 计划 REQUIRED 引用 > 关键词自动匹配
```

## 常见问题

### Q: 技能未加载怎么办？

**检查清单**：
- [ ] `.openclaw/skills/superpowers-openclaw` 链接存在
- [ ] `SKILL.md` 存在且配置正确
- [ ] OpenClaw 已重启（加载新技能）

**解决**：
```bash
# 检查链接
ls -la .openclaw/skills/

# 检查 SKILL.md
cat SKILL.md

# 重启 OpenClaw
openclaw gateway restart
```

### Q: 系统技能和项目技能冲突？

**不会冲突**，它们是互补关系：

| 系统技能 | 项目技能 | 关系 |
|----------|----------|------|
| 定义框架 | 具体实践 | 互补 |
| 通用规范 | 本地规范 | 扩展 |
| 必须遵守 | 建议遵守 | 层次 |

### Q: 如何禁用某个系统技能？

在 `SKILL.md` 中配置：

```yaml
---
superpowers: enabled
exclude:
  - using-git-worktrees  # 禁用不需要的技能
---
```

## 总结

本项目通过三种方式集成 Superpowers：

1. **符号链接**：`.openclaw/skills/superpowers-openclaw -> ~/.qclaw/skills/superpowers-openclaw`
2. **项目配置**：`SKILL.md` 声明启用 Superpowers
3. **技能扩展**：`skills/` 目录添加项目自定义技能

**使用方式**：
- 自动触发：OpenClaw 根据场景自动加载
- 显式引用：`使用 superpowers-open:xxx`
- 计划引用：`**REQUIRED:** Use superpowers-open:xxx`

> **核心原则**：系统技能定义「应该怎么做」，项目技能定义「具体怎么做」，两者结合形成完整工作流。
