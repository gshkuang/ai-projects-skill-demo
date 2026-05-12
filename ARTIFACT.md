# Superpowers Demo 项目治理体系

## 目标

将 `superpowers-demo` 打造为基于 Superpowers 工作流 + 美团 Agent 评测思路的**项目治理示例**，而非简单的代码模板。

## 核心认知

### 美团洞察
> 用「评测 Agent」的思路管理 AI Coding：先团队共识，再固化规则，最后 AI 执行约束。

**关键顺序**：人人对齐 → 人机对齐。很多团队反着来，以为配好规则就完事了，但**真正的瓶颈在人，不在工具**。

### Superpowers 定位
**规范的执行引擎** —— 把写在文档里的「应该怎么做」，变成 AI 引导的「必须这样做」。

## 项目结构

```
superpowers-demo/
├── 📁 .github/                    # CI 硬约束层
│   ├── 📁 workflows/
│   │   └── ai-code-review.yml     # PR 时自动检查规则
│   └── pull_request_template.md   # 提交者自查清单
│
├── 📁 docs/                       # 文档体系
│   ├── superpowers-guide.md       # 工作流指南（核心认知）
│   ├── onboarding.md              # 新人上手指南
│   ├── spec-reference.md          # 规范作用范围速查表
│   ├── workflow-diagram.md        # 流程图
│   └── 📁 plans/                  # 实施计划（Superpowers 输出）
│       └── 2026-05-13-task-manager.md
│
├── 📁 skills/                     # Superpowers 技能（中约束层）
│   ├── tdd.md                     # 测试驱动开发流程
│   └── code-review.md             # 代码审查规范
│
├── 📁 src/                        # 源代码（示例实现）
│   ├── __init__.py
│   └── task_manager.py            # 任务管理器（TDD 示例）
│
├── 📁 tests/                      # 测试（示例）
│   ├── __init__.py
│   └── test_task_manager.py       # 5/5 测试通过
│
├── .cursorrules                   # AI 编码规范（软约束层）
└── README.md                      # 项目入口
```

## 三层防护体系

| 层级 | 文件 | 约束强度 | 执行方式 | 作用阶段 |
|------|------|----------|----------|----------|
| **IDE 层** | `.cursorrules` | 🟢 软约束 | AI 编码时参考 | 编码时 |
| **本地层** | `skills/*.md` | 🟡 中约束 | 人工 + AI 执行 | 开发全流程 |
| **CI 层** | `.github/workflows/` | 🔴 硬约束 | 机器自动检查 | PR/Push 时 |

## 关键文件说明

### 1. `.cursorrules` — AI 编码规范
- **作用对象**：Cursor/VSCode 等 IDE 的 AI 助手
- **作用阶段**：写代码的每一刻
- **强制力**：软约束（AI 参考，可 override）

### 2. `skills/*.md` — Superpowers 技能
- **作用对象**：开发者 + AI
- **作用阶段**：开发全流程
- **强制力**：中约束（人工参考 + AI 自动加载）

| 技能文件 | 触发条件 |
|----------|----------|
| `skills/tdd.md` | 任何新功能/修复/重构 |
| `skills/code-review.md` | 创建 PR 或审查 |

### 3. `.github/workflows/ai-code-review.yml` — CI 流水线
- **作用对象**：所有提交到仓库的代码
- **作用阶段**：PR 创建/更新、Push 到 main
- **强制力**：硬约束（不通过无法合并）

**检查项**：
- 组件里禁止直接调用 API/SQL
- 必须有对应测试文件
- 测试覆盖率 > 80%
- 所有测试通过
- 代码风格合规

## 开发流程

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

## TDD 示例记录

| 阶段 | 状态 | 说明 |
|------|------|------|
| RED | ✅ | 测试先写，运行失败（ModuleNotFoundError） |
| GREEN | ✅ | 最小实现，5/5 测试通过 |
| REFACTOR | - | 当前实现已足够简洁 |

## Git 提交记录

```
630787b feat: add task manager with TDD
960571d docs: add plan and readme
4ea7277 feat: 完善 Superpowers 项目治理体系
```

## 核心设计原则

| 原则 | 说明 |
|------|------|
| **预防 > 检查** | `.cursorrules` 让 AI 尽量写对，减少返工 |
| **人工 + 机器** | 软约束引导，硬约束兜底 |
| **渐进式约束** | 编码时软 → 提交时中 → PR 时硬 |
| **可追溯** | PR 模板和决策记录留下审计痕迹 |

## 与美团实践的对应

| 美团实践 | 本项目实现 |
|----------|-----------|
| 人人对齐（团队共识） | `docs/onboarding.md` + `docs/decisions/` |
| 人机对齐（AI Rule） | `.cursorrules` + `skills/` |
| 重构 SOP | `skills/tdd.md` + `skills/refactoring.md` |
| Pre-PR 机制 | `.github/workflows/ai-code-review.yml` |
| 技术债梳理 | `docs/plans/` 记录每次重构 |

## 使用方式

### 作为学习示例

```bash
# 1. 阅读核心文档
cat docs/superpowers-guide.md      # 完整工作流指南
cat docs/spec-reference.md         # 规范作用范围速查

# 2. 运行示例
python3 -m pytest tests/ -v        # 5 passed

# 3. 查看 TDD 流程
cat docs/plans/2026-05-13-task-manager.md
```

### 作为项目模板

```bash
# 复制整个项目作为新项目的起点
cp -r superpowers-demo my-new-project
cd my-new-project

# 修改项目信息
# 保留 .cursorrules, skills/, .github/ 等治理文件
# 替换 src/ 和 tests/ 为实际业务代码
```

## 总结

Superpowers 在这个项目中的角色：**规范的执行引擎**

- 把「应该怎么做」变成「必须这样做」
- 把静态文档变成动态流程
- 让 AI 不仅是编码助手，更是流程监督者

> **最终目标**：把「好的实践」变成「默认行为」，不需要靠人记住，靠系统保证。
