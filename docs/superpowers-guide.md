# Superpowers 工作流指南

> 基于美团 31 万行代码重构实践 + Superpowers 方法论的项目治理方案

---

## 核心思想

### 美团洞察：用「评测 Agent」的思路管理 AI Coding

```
标准对齐（人人对齐）→ 人机对齐
     ↓                      ↓
 团队形成共识           固化成 AI 可执行约束
     ↓                      ↓
 讨论分层原则、          写成 .cursorrules
 建模方式、               + skills/
 依赖边界
```

**关键顺序**：先有人人统一共识，再配置 AI Rule。很多团队反着来，以为配好规则就完事了，但**真正的瓶颈在人，不在工具**。

### Superpowers 定位

Superpowers 是**规范的执行引擎** —— 它把写在文档里的「应该怎么做」，变成 AI 引导的「必须这样做」。

| 模式 | 规范形态 | 执行方式 |
|------|----------|----------|
| 传统 | 静态文档 | 靠人记住、自觉执行 |
| Superpowers | 动态技能 | AI 自动加载、强制引导 |

---

## 项目结构

```
superpowers-demo/
│
├── 📁 .github/
│   ├── 📁 workflows/
│   │   └── ai-code-review.yml      # CI 硬约束：PR 时自动检查
│   └── pull_request_template.md    # PR 中约束：提交者自查清单
│
├── 📁 docs/
│   ├── 📁 plans/                   # 实施计划（开发前编写）
│   │   └── 2026-05-13-task-manager.md
│   ├── onboarding.md               # 新人上手指南（软约束）
│   ├── spec-reference.md           # 规范作用范围速查表
│   ├── workflow-diagram.md         # 流程图
│   └── superpowers-guide.md        # 本文件：认知与见解
│
├── 📁 skills/                      # Superpowers 技能（中约束）
│   ├── tdd.md                      # 测试驱动开发流程
│   └── code-review.md              # 代码审查规范
│
├── 📁 src/                         # 源代码
│   ├── __init__.py
│   └── task_manager.py             # 示例实现
│
├── 📁 tests/                       # 测试
│   ├── __init__.py
│   └── test_task_manager.py        # 示例测试
│
├── .cursorrules                    # AI 编码规范（软约束）
└── README.md                       # 项目说明
```

---

## 三层防护体系

### 约束强度金字塔

```
                    🔴 硬约束
                 .github/workflows/
                 不通过无法合并（机器执行）
                      
                 🟡 中约束
              skills/ + PR Template
              人工执行，有检查清单
              
              🟢 软约束
           .cursorrules + docs/
           参考性质，依赖自觉
```

### 各层详解

| 层级 | 文件 | 作用对象 | 执行时机 | 强制力 |
|------|------|----------|----------|--------|
| **IDE 层** | `.cursorrules` | AI 助手 | 编码时 | 🟢 软约束 |
| **本地层** | `skills/*.md` | 开发者 + AI | 各阶段 | 🟡 中约束 |
| **CI 层** | `.github/workflows/` | 所有代码 | PR/Push | 🔴 硬约束 |

---

## 各文件作用范围与阶段

### 1. `.cursorrules` — AI 编码规范

| 属性 | 说明 |
|------|------|
| 作用对象 | Cursor/VSCode 等 IDE 的 AI 助手 |
| 作用阶段 | 写代码的每一刻 |
| 触发时机 | 打开项目自动加载 |
| 强制力 | 软约束（AI 参考，可 override） |

**典型场景**：
```
你：帮我写个用户列表组件
AI：读取 .cursorrules → 知道组件不能写业务逻辑 → 只写 UI 展示代码
```

### 2. `skills/*.md` — Superpowers 技能

| 技能文件 | 作用对象 | 作用阶段 | 触发条件 |
|----------|----------|----------|----------|
| `skills/tdd.md` | 开发者 | 写代码前 | 任何新功能/修复/重构 |
| `skills/code-review.md` | 提交者 + 审查者 | PR 时 | 创建 PR 或审查 |

**强制力**：中约束
- 人工参考执行
- OpenClaw 可自动加载匹配的技能
- 违反不会阻断，但会被指出

**典型场景**：
```
开发者：我要加个新功能
OpenClaw：检测到需求 → 自动加载 skills/tdd.md → 引导先写测试
```

### 3. `.github/workflows/ai-code-review.yml` — CI 流水线

| 属性 | 说明 |
|------|------|
| 作用对象 | 所有提交到仓库的代码 |
| 作用阶段 | PR 创建/更新、Push 到 main |
| 强制力 | 硬约束（不通过无法合并） |

**检查项**：
- 组件里禁止直接调用 API/SQL
- 必须有对应测试文件
- 测试覆盖率 > 80%
- 所有测试通过
- 代码风格合规

### 4. `docs/plans/*.md` — 实施计划

| 属性 | 说明 |
|------|------|
| 作用对象 | 当前任务的开发者 |
| 作用阶段 | 开发前（设计阶段） |
| 强制力 | 中约束（计划内必须完成） |

**作用**：强制先设计后编码，拆分为可执行步骤。

---

## 开发流程

### 完整流程图

```
入职阶段
    ↓
[docs/onboarding.md] → 了解规范
    ↓
需求阶段
    ↓
[docs/plans/*.md] → 编写实施计划
    ↓
编码阶段
    ↓
[.cursorrules] → AI 辅助编码（软约束）
[skills/tdd.md] → 指导 TDD 流程
    ↓
提交阶段
    ↓
[Git Hooks] → 本地检查（可选）
    ↓
PR 阶段
    ↓
[PR Template] → 提交者自查
[skills/code-review.md] → 审查者检查
[.github/workflows/] → CI 自动检查（硬约束）
    ↓
合并阶段
    ↓
[docs/decisions/*.md] → 记录重大决策
```

### TDD 流程（强制）

```
RED → GREEN → REFACTOR

1. RED - 写测试，运行，确认失败
2. GREEN - 写最小实现，运行，确认通过
3. REFACTOR - 清理代码，保持测试通过
```

---

## Superpowers 的核心价值

### 1. 技能加载器 — 自动匹配场景

```
开发者：我要重构这段代码
    ↓
OpenClaw 检测到关键词 "重构"
    ↓
自动加载 skills/refactoring.md
    ↓
按规范执行重构流程
```

### 2. 流程强制执行 — 不执行就阻断

| 技能 | 阻断点 | 不执行会怎样 |
|------|--------|-------------|
| `tdd.md` | 写代码前必须先写测试 | 跳过测试直接写实现 → 违反规范 |
| `code-review.md` | PR 合并前必须审查 | 未审查就合并 → 流程违规 |

### 3. 规范的可执行化

```
传统方式：
文档写"要TDD" → 开发者阅读 → 可能遵守 → 可能忘记

Superpowers 方式：
skills/tdd.md → OpenClaw 加载 → 强制引导 RED-GREEN-REFACTOR → 每一步检查
```

---

## 实际效果对比

| 场景 | 无 Superpowers | 有 Superpowers |
|------|---------------|----------------|
| 新功能开发 | 开发者凭经验写代码 | AI 加载 TDD 技能，强制先写测试 |
| 代码审查 | 审查者凭感觉看代码 | 按 checklist 逐项检查，不遗漏 |
| Bug 修复 | 直接改代码 | 先写复现测试，再修复，防止回归 |
| 重构 | 边改边祈祷 | 按四阶段流程，每步验证 |

---

## 美团实践与本项目的对应

| 美团实践 | 本项目实现 |
|----------|-----------|
| 人人对齐（团队共识） | `docs/onboarding.md` + `docs/decisions/` |
| 人机对齐（AI Rule） | `.cursorrules` + `skills/` |
| 重构 SOP | `skills/tdd.md` + `skills/refactoring.md` |
| Pre-PR 机制 | `.github/workflows/ai-code-review.yml` |
| 技术债梳理 | `docs/plans/` 记录每次重构 |

---

## 快速开始

### 1. 理解规范

阅读以下文件（按顺序）：
1. `docs/onboarding.md` — 了解项目架构和流程
2. `docs/spec-reference.md` — 了解各文件作用
3. `skills/tdd.md` — 了解 TDD 流程

### 2. 开发新功能

```bash
# 1. 编写计划
cat > docs/plans/YYYY-MM-DD-feature.md << 'EOF'
# Feature Implementation Plan
...
EOF

# 2. 按 TDD 开发
# - 先写测试（RED）
# - 写实现（GREEN）
# - 重构（REFACTOR）

# 3. 本地验证
python3 -m pytest tests/ -v

# 4. 提交 PR（使用模板）
# 5. 等待 CI 检查
```

### 3. 运行示例

```bash
# 运行测试
python3 -m pytest tests/test_task_manager.py -v

# 预期输出：5 passed
```

---

## 关键设计原则

| 原则 | 说明 |
|------|------|
| **预防 > 检查** | `.cursorrules` 让 AI 尽量写对，减少返工 |
| **人工 + 机器** | 软约束引导，硬约束兜底 |
| **渐进式约束** | 编码时软 → 提交时中 → PR 时硬 |
| **可追溯** | PR 模板和决策记录留下审计痕迹 |

---

## 总结

Superpowers 在这个项目中的角色：**规范的执行引擎**

- 把「应该怎么做」变成「必须这样做」
- 把静态文档变成动态流程
- 让 AI 不仅是编码助手，更是流程监督者

> **最终目标**：把「好的实践」变成「默认行为」，不需要靠人记住，靠系统保证。
