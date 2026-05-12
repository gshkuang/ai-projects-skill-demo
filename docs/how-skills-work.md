# Superpowers 技能如何被调用

## 核心机制

Superpowers 技能通过 **OpenClaw 的 skill 自动发现机制** 被调用，基于 `description` 字段匹配触发条件。

## 技能文件结构

```markdown
---
name: skill-name
description: >
  当 [触发条件] 时使用此技能。
  [具体说明]
metadata:
  openclaw:
    emoji: "🧪"
---

# 技能内容

## 执行步骤
...

## 检查清单
...
```

**关键字段**：`description` —— 定义何时触发此技能。

## 触发方式

### 方式一：关键词匹配（自动）

```
用户：我要重构这段代码
     ↓
OpenClaw 检测到关键词 "重构"
     ↓
扫描 skills/ 目录下所有 .md 文件
     ↓
匹配到 skills/refactoring.md 的 description 包含 "重构"
     ↓
自动加载并执行该技能
```

### 方式二：显式引用（手动）

```
用户：使用 superpowers-open:tdd 来开发这个功能
     ↓
OpenClaw 直接加载 skills/tdd.md
     ↓
按技能步骤执行
```

### 方式三：计划引用（结构化）

```markdown
# 实施计划

### 任务 1：xxx

**REQUIRED:** Use superpowers-open:tdd

- [ ] 步骤 1：写失败测试
- [ ] 步骤 2：运行确认失败
...
```

## 本项目中的技能触发示例

### 场景 1：开发新功能

```
用户：我要添加一个删除任务的功能

OpenClaw 思考：
1. 检测到 "添加" + "功能" → 匹配 skills/tdd.md
2. 加载 TDD 技能
3. 按 RED-GREEN-REFACTOR 引导用户

输出：
"我将使用 TDD 流程来开发这个功能。

**RED** - 先写测试：
```python
def test_delete_task():
    manager = TaskManager()
    manager.add_task("待删除")
    result = manager.delete_task(1)
    assert result is True
    assert len(manager.list_tasks()) == 0
```

运行测试，确认失败..."
```

### 场景 2：代码审查

```
用户：审查这个 PR

OpenClaw 思考：
1. 检测到 "审查" + "PR" → 匹配 skills/code-review.md
2. 加载代码审查技能
3. 按 checklist 逐项检查

输出：
"我将按代码审查规范进行检查。

**自查清单：**
- [ ] 功能正确性
- [ ] 测试覆盖
- [ ] 代码质量
- [ ] 架构合规
...

**检查结果：**
1. ❌ 缺少边界测试（delete_task 不存在的情况）
2. ✅ 命名清晰
..."
```

### 场景 3：Bug 修复

```
用户：修复这个 Bug：删除不存在的任务时报错

OpenClaw 思考：
1. 检测到 "修复" + "Bug" → 匹配 skills/debugging.md
2. 加载调试技能
3. 按四阶段流程执行

输出：
"我将按系统调试流程处理这个 Bug。

**阶段 1：根因调查**
- 复现步骤：...
- 实际结果：...
- 预期结果：...

**阶段 2：模式分析**
- 类似问题：...

**阶段 3：假设检验**
- 假设：缺少空值检查
- 验证：...

**阶段 4：修复验证**
- 修复代码：...
- 回归测试：..."
```

## 技能调用链

```
用户输入
    ↓
OpenClaw 语义分析
    ↓
┌─────────────────────────────────────┐
│  匹配 skills/*.md 的 description    │
│                                     │
│  "重构" → refactoring.md           │
│  "测试" → tdd.md                   │
│  "审查" → code-review.md           │
│  "Bug"  → debugging.md             │
└─────────────────────────────────────┘
    ↓
加载匹配的技能文件
    ↓
按技能步骤执行
    ↓
输出结果
```

## 如何验证技能被调用

### 方法 1：查看 AI 回复开头

```
✅ 技能已加载："我将使用 TDD 技能来开发..."
❌ 未加载：直接写代码，没有提到 TDD 流程
```

### 方法 2：检查是否按技能步骤执行

| 技能 | 验证点 |
|------|--------|
| TDD | 是否先写测试？是否看过测试失败？ |
| Code Review | 是否按 checklist 检查？ |
| Debugging | 是否分四阶段？ |

### 方法 3：显式要求

```
用户：请使用 skills/tdd.md 来开发这个功能

这样 OpenClaw 会明确加载该技能。
```

## 技能优先级

```
1. 用户显式指令（最高）
   "使用 TDD"
   
2. 计划中的 REQUIRED 引用
   "**REQUIRED:** Use superpowers-open:tdd"
   
3. 关键词自动匹配（最低）
   用户说 "测试" → 自动加载 tdd.md
```

## 常见问题

**Q: 为什么技能没有被调用？**

可能原因：
1. description 关键词不匹配
2. 有其他更高优先级的指令
3. OpenClaw 未扫描到 skills 目录

**解决方法**：
```
用户：使用 skills/tdd.md 的技能来执行
```

**Q: 可以同时调用多个技能吗？**

可以，按顺序执行：
```
1. 加载 brainstorming.md → 设计
2. 加载 writing-plans.md → 写计划
3. 加载 tdd.md → 开发
4. 加载 code-review.md → 审查
```

**Q: 技能文件修改后需要重启吗？**

不需要，OpenClaw 每次都会读取最新的 skills/*.md 文件。

## 最佳实践

1. **显式声明**：在计划中使用 `**REQUIRED:** Use superpowers-open:xxx`
2. **关键词明确**：用户描述时包含技能关键词
3. **验证执行**：检查 AI 是否按技能步骤执行
4. **反馈调整**：技能未触发时，显式指定
