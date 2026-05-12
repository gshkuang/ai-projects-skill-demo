# Superpowers Demo Project

⚡ 基于 Superpowers 工作流 + 美团 Agent 评测思路的项目治理示例

> 用「评测 Agent」的思路管理 AI Coding：先团队共识，再固化规则，最后 AI 执行约束。

## 核心文档

| 文档 | 作用 |
|------|------|
| [`docs/superpowers-guide.md`](docs/superpowers-guide.md) | **必读**：完整的工作流指南和认知 |
| [`docs/onboarding.md`](docs/onboarding.md) | 新人上手指南 |
| [`docs/spec-reference.md`](docs/spec-reference.md) | 规范作用范围速查表 |
| [`skills/tdd.md`](skills/tdd.md) | TDD 流程规范 |
| [`skills/code-review.md`](skills/code-review.md) | 代码审查规范 |

## 项目结构

```
.
├── 📁 .github/
│   ├── 📁 workflows/
│   │   └── ai-code-review.yml      # CI 硬约束
│   └── pull_request_template.md    # PR 自查清单
│
├── 📁 docs/
│   ├── superpowers-guide.md        # 工作流指南（必读）
│   ├── onboarding.md               # 新人指南
│   ├── spec-reference.md           # 规范速查
│   ├── workflow-diagram.md         # 流程图
│   └── 📁 plans/                   # 实施计划
│       └── 2026-05-13-task-manager.md
│
├── 📁 skills/                      # Superpowers 技能
│   ├── tdd.md                      # 测试驱动开发
│   └── code-review.md              # 代码审查
│
├── 📁 src/                         # 源代码
│   └── task_manager.py             # 示例实现
│
├── 📁 tests/                       # 测试
│   └── test_task_manager.py        # 示例测试
│
├── .cursorrules                    # AI 编码规范
└── README.md
```

## 快速开始

### 1. 阅读指南

```bash
# 按顺序阅读
cat docs/superpowers-guide.md    # 完整工作流指南
cat docs/onboarding.md           # 项目架构和流程
cat skills/tdd.md                # TDD 规范
```

### 2. 运行示例

```bash
# 运行测试
python3 -m pytest tests/ -v

# 预期输出：5 passed
```

### 3. 开发新功能

```bash
# 1. 编写计划
cat > docs/plans/YYYY-MM-DD-feature.md << 'EOF'
# Feature Implementation Plan
...
EOF

# 2. 按 TDD 开发（参考 skills/tdd.md）
# 3. 本地验证
python3 -m pytest tests/ -v

# 4. 提交 PR（使用 .github/pull_request_template.md）
```

## 三层防护体系

| 层级 | 文件 | 约束强度 | 执行方式 |
|------|------|----------|----------|
| **IDE 层** | `.cursorrules` | 🟢 软约束 | AI 编码时参考 |
| **本地层** | `skills/*.md` | 🟡 中约束 | 人工 + AI 执行 |
| **CI 层** | `.github/workflows/` | 🔴 硬约束 | 机器自动检查 |

## TDD 执行记录（示例）

| 阶段 | 状态 | 说明 |
|------|------|------|
| RED | ✅ | 测试先写，运行失败（模块不存在） |
| GREEN | ✅ | 最小实现，5/5 测试通过 |
| REFACTOR | - | 当前实现已足够简洁 |

## Git 提交

```
630787b feat: add task manager with TDD
960571d docs: add plan and readme
```
