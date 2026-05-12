# 新人上手指南

## 项目架构

```
src/
├── components/     # UI 组件（纯展示）
├── services/       # 业务逻辑
├── api/            # API 调用封装
├── repositories/   # 数据访问
├── utils/          # 工具函数
└── types/          # 全局类型
```

**核心原则**：分层调用，禁止跨层
- ✅ 组件 → 服务 → API → 仓库
- ❌ 组件 → 仓库（跨层）
- ❌ 组件 → API（应该走服务）

## 开发流程（Superpowers）

### 1. 需求分析
- 阅读需求文档
- 有疑问先确认，不要假设

### 2. 编写计划
- 在 `docs/plans/YYYY-MM-DD-feature.md` 写实施计划
- 拆分为 2-5 分钟的小任务

### 3. TDD 开发
```bash
# 先写测试
# 运行测试，确认失败
npm test -- test-file

# 写实现
# 运行测试，确认通过
npm test -- test-file

# 重构
# 保持测试通过
```

### 4. 提交前检查
```bash
npm test        # 所有测试通过
npm run lint    # 代码风格检查
```

### 5. 提交 PR
- 使用 PR 模板
- 审查者按 `skills/code-review.md` 检查

## 常用命令

```bash
# 安装依赖
npm install

# 开发模式
npm run dev

# 运行测试
npm test

# 运行单个测试
npm test -- file-name

# 代码风格检查
npm run lint

# 自动修复风格
npm run lint:fix
```

## 规范文件

| 文件 | 用途 |
|------|------|
| `.cursorrules` | AI 编码助手规则 |
| `skills/tdd.md` | TDD 流程规范 |
| `skills/code-review.md` | 代码审查规范 |
| `.github/workflows/ai-code-review.yml` | CI 自动检查 |
