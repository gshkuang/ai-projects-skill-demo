---
name: git-workflow
description: >
  当需要提交代码、创建分支、合并代码、处理冲突时使用此技能。
  触发关键词：提交、commit、分支、branch、合并、merge、冲突、rebase。
---

# Git 工作流技能（强制）

## 分支策略

```
main                    # 生产分支，永远可部署
  ↑
develop                 # 开发分支，集成测试通过
  ↑
feature/task-manager    # 功能分支，从 develop 创建
  ↑
bugfix/fix-memory-leak  # 修复分支，从 main 创建
```

## 提交规范

### 提交信息格式
```
<type>: <subject>

<body>

<footer>
```

### 类型（type）

| 类型 | 用途 | 示例 |
|------|------|------|
| `feat` | 新功能 | `feat: 添加任务删除功能` |
| `fix` | 修复 Bug | `fix: 修复任务ID重复问题` |
| `refactor` | 重构 | `refactor: 提取验证函数` |
| `test` | 测试 | `test: 添加边界测试` |
| `docs` | 文档 | `docs: 更新 API 文档` |
| `style` | 格式 | `style: 修复缩进` |
| `chore` | 杂项 | `chore: 更新依赖` |

### 示例
```bash
# 好的提交信息
git commit -m "feat: 添加任务删除功能

- 实现 delete_task 方法
- 添加对应单元测试
- 更新命令行入口

Closes #123"

# 不好的提交信息
git commit -m "update"           # ❌ 太模糊
git commit -m "fix bug"          # ❌ 没说修什么
git commit -m "一些修改"          # ❌ 无用信息
```

## 开发流程

### 1. 创建功能分支

```bash
# 从 develop 创建
 git checkout develop
 git pull origin develop
 git checkout -b feature/task-manager

# 分支命名规范
feature/<功能名>      # 新功能
bugfix/<bug描述>      # Bug 修复
hotfix/<紧急修复>     # 生产环境紧急修复
refactor/<重构描述>   # 重构
```

### 2. 开发（遵循 TDD）

```bash
# 小步提交
 git add tests/test_task_manager.py
 git commit -m "test: 添加任务管理器测试"

 git add src/task_manager.py
 git commit -m "feat: 实现任务管理器"

 git add src/main.py
 git commit -m "feat: 添加命令行入口"
```

### 3. 保持分支同步

```bash
# 定期同步 develop
 git checkout develop
 git pull origin develop
 git checkout feature/task-manager
 git rebase develop

# 解决冲突（如果有）
# 1. 编辑冲突文件
# 2. git add <文件>
# 3. git rebase --continue
```

### 4. 提交前检查

```bash
# 运行测试
 python3 -m pytest tests/ -v

# 检查代码风格
 npm run lint

# 查看变更
 git diff --cached

# 确认无误后提交
 git push origin feature/task-manager
```

### 5. 创建 Pull Request

```bash
# 推送到远程
 git push origin feature/task-manager

# 在 GitHub 创建 PR
# 使用 PR 模板填写信息
```

### 6. 代码审查

```
审查者按 skills/code-review.md 检查：
- 功能正确性
- 测试覆盖
- 代码质量
- 架构合规
```

### 7. 合并

```bash
# 审查通过后合并
# 使用 Squash Merge 保持历史整洁

 git checkout develop
 git merge --squash feature/task-manager
 git commit -m "feat: 添加任务管理器功能

- 实现增删改查
- 添加命令行入口
- 完整测试覆盖

Squashed from feature/task-manager"
```

## 提交频率

| 场景 | 频率 | 示例 |
|------|------|------|
| 写测试 | 每个测试后 | `test: 添加空值检查测试` |
| 写实现 | 每个功能后 | `feat: 实现空值检查` |
| 重构 | 每个重构后 | `refactor: 提取验证函数` |
| 修复 | 每个修复后 | `fix: 修复空指针异常` |

**原则**：小步提交，频繁提交。

## 禁止行为

- ❌ 直接在 main 分支开发
- ❌ 提交未测试的代码
- ❌ 提交信息模糊
- ❌ 一个提交做太多事
- ❌ 提交敏感信息（密码、密钥）
- ❌ 强制推送（force push）到共享分支

## 紧急修复流程

```bash
# 1. 从 main 创建 hotfix 分支
 git checkout main
 git checkout -b hotfix/critical-fix

# 2. 修复（最小改动）
# 3. 测试
# 4. 提交

# 5. 合并到 main 和 develop
 git checkout main
 git merge hotfix/critical-fix
 git tag v1.0.1

 git checkout develop
 git merge hotfix/critical-fix

# 6. 删除分支
 git branch -d hotfix/critical-fix
```

## 常用命令速查

```bash
# 查看状态
 git status

# 查看历史
 git log --oneline --graph

# 撤销修改
 git checkout -- <file>        # 撤销文件修改
 git reset HEAD <file>         # 撤销暂存
 git commit --amend            # 修改最后一次提交

# 分支操作
 git branch -a                 # 查看所有分支
 git branch -d <branch>        # 删除分支
 git branch -D <branch>        # 强制删除

# 储藏
 git stash                     # 储藏当前修改
 git stash pop                 # 恢复储藏

# 查看差异
 git diff                      # 工作区 vs 暂存区
 git diff --cached             # 暂存区 vs 最新提交
 git diff HEAD~1               # 最新提交 vs 上一次
```

## 检查清单

### 提交前
- [ ] 代码能运行
- [ ] 测试通过
- [ ] 代码风格合规
- [ ] 提交信息规范

### PR 前
- [ ] 分支已同步最新 develop
- [ ] 冲突已解决
- [ ] 所有检查通过

### 合并后
- [ ] 删除功能分支
- [ ] 更新文档
- [ ] 通知相关人员
