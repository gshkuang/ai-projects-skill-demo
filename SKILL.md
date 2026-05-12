---
superpowers: enabled
description: >
  本项目启用 Superpowers 工作流。
  自动加载 superpowers-openclaw 技能集合。
  所有开发活动遵循 Superpowers 规范。
---

# Superpowers Demo - 技能配置

## 启用的系统技能

本项目自动加载以下 Superpowers 技能：

| 技能 | 触发条件 | 作用 |
|------|----------|------|
| using-superpowers-open | 始终激活 | 工具映射、触发协调 |
| brainstorming | 创意工作前 | 设计先行 |
| writing-plans | 有需求后 | 编写实施计划 |
| executing-plans | 执行计划时 | 按步骤执行 |
| test-driven-development | 编码前 | TDD 流程 |
| systematic-debugging | 发现 Bug | 四阶段调试 |
| verification-before-completion | 声称完成前 | 验证检查 |
| requesting-code-review | 提交 PR 前 | 自查清单 |
| receiving-code-review | 收到审查 | 验证实施 |

## 项目自定义技能

位于 `skills/` 目录，扩展系统技能：

- `skills/tdd.md` — 系统 TDD 技能的具体实践
- `skills/code-review.md` — 系统审查技能的本地化
- `skills/refactoring.md` — 重构规范
- `skills/debugging.md` — 调试流程
- `skills/git-workflow.md` — Git 规范
- `skills/documentation.md` — 文档规范

## 使用方式

### 方式一：自动触发

OpenClaw 自动检测场景并加载对应技能：

```
用户：我要添加新功能
     ↓
OpenClaw 检测到 "添加" + "功能"
     ↓
自动加载：
  1. brainstorming（设计）
  2. writing-plans（写计划）
  3. test-driven-development（TDD 开发）
```

### 方式二：显式引用

```
用户：使用 superpowers-open:brainstorming 来分析需求
     ↓
OpenClaw 加载系统 brainstorming 技能
     ↓
按技能步骤执行
```

### 方式三：计划中引用

```markdown
### 任务 1：添加删除功能

**REQUIRED:** Use superpowers-open:test-driven-development

- [ ] 步骤 1：编写失败测试
- [ ] 步骤 2：运行确认失败
- [ ] 步骤 3：编写实现
- [ ] 步骤 4：运行确认通过
```

## 技能优先级

```
1. 用户显式指令（最高）
   "使用 superpowers-open:tdd"

2. 项目 SKILL.md 配置
   本项目启用 superpowers

3. 计划中的 REQUIRED 引用
   "**REQUIRED:** Use superpowers-open:xxx"

4. 关键词自动匹配（最低）
   用户说 "测试" → 自动加载 tdd
```

## 验证技能加载

### 查看加载的技能

```bash
# 在 OpenClaw 会话中询问
用户：当前加载了哪些技能？
```

### 检查技能触发

```bash
# 测试关键词触发
用户：我要重构这段代码

预期：OpenClaw 加载 refactoring 技能
输出："我将使用 refactoring 技能来指导重构..."
```

## 故障排查

### 技能未加载

**原因**：
1. OpenClaw 未扫描到技能目录
2. 描述关键词不匹配
3. 技能被其他指令覆盖

**解决**：
```
用户：显式加载 superpowers-openclaw 技能集合
或
用户：使用 superpowers-open:tdd 来开发
```

### 技能冲突

**场景**：系统技能和项目技能同时匹配

**解决**：
- 系统技能提供框架
- 项目技能提供具体实践
- 两者互补，不冲突

## 配置说明

### 项目级配置（SKILL.md）

```yaml
---
superpowers: enabled
skills:
  - superpowers-openclaw
  - custom-skills
---
```

### 用户级配置（可选）

在 `~/.openclaw/config.yaml` 中：

```yaml
skills:
  directories:
    - ~/.qclaw/skills/superpowers-openclaw
    - ./skills
```

## 总结

本项目通过以下方式使用 Superpowers：

1. **系统技能**：通过符号链接加载 `superpowers-openclaw`
2. **项目技能**：在 `skills/` 目录扩展具体实践
3. **自动触发**：OpenClaw 根据场景自动匹配
4. **显式引用**：用户或计划显式指定技能

> **核心原则**：系统技能定义「应该怎么做」，项目技能定义「具体怎么做」，两者结合形成完整工作流。
