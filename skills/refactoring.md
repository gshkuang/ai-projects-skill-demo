---
name: refactoring-guide
description: >
  当需要重构代码、改善代码结构、消除技术债时使用此技能。
  触发关键词：重构、代码坏味道、技术债、改善结构、优化代码。
---

# 重构技能（强制）

## 核心原则

> **重构不改变行为，只改善结构。**

如果重构后功能变了，那不是重构，是重写。

## 执行步骤

### 阶段 1：识别坏味道

**常见代码坏味道：**

| 坏味道 | 症状 | 重构手法 |
|--------|------|----------|
| 长函数 | 超过 50 行 | 提取函数 |
| 重复代码 | 相同/相似代码出现多次 | 提取公共部分 |
| 魔法数字 | 裸数字含义不明 | 提取常量 |
| 深层嵌套 | if 嵌套超过 3 层 | 提前返回/卫语句 |
| 过大类 | 类负责太多事 | 提取类 |
| 过长参数 | 参数超过 4 个 | 引入参数对象 |

### 阶段 2：确保测试覆盖

**重构前必须：**
- [ ] 有测试覆盖要重构的代码
- [ ] 所有测试通过
- [ ] 测试覆盖了各种边界情况

**如果没有测试：**
1. 先写测试（参考 skills/tdd.md）
2. 确认测试通过
3. 开始重构

### 阶段 3：小步重构

**每次只做一件事：**

```python
# ❌ 一次改太多
def refactor_everything():
    # 改命名 + 提取函数 + 改结构
    pass

# ✅ 小步进行
# 步骤 1：改命名
# 步骤 2：提取函数
# 步骤 3：改结构
# 每步后运行测试
```

**重构节奏：**
```
1. 识别一个坏味道
2. 应用一个重构手法
3. 运行测试（必须全部通过）
4. 提交（小步提交）
5. 重复
```

### 阶段 4：验证

**重构后检查：**
- [ ] 所有测试通过
- [ ] 功能行为未改变
- [ ] 代码更易读
- [ ] 代码更易维护

## 常见重构手法

### 1. 提取函数

```python
# 重构前
def process_order(order):
    # 验证订单
    if not order.get('items'):
        raise ValueError('订单不能为空')
    if order.get('total', 0) <= 0:
        raise ValueError('订单金额必须大于0')
    
    # 计算折扣
    discount = 0
    if order.get('total', 0) > 100:
        discount = order['total'] * 0.1
    
    # 保存订单
    save_to_db(order)

# 重构后
def process_order(order):
    validate_order(order)
    discount = calculate_discount(order)
    save_order(order, discount)

def validate_order(order):
    if not order.get('items'):
        raise ValueError('订单不能为空')
    if order.get('total', 0) <= 0:
        raise ValueError('订单金额必须大于0')

def calculate_discount(order):
    if order.get('total', 0) > 100:
        return order['total'] * 0.1
    return 0

def save_order(order, discount):
    order['discount'] = discount
    save_to_db(order)
```

### 2. 引入卫语句

```python
# 重构前
def get_price(product):
    if product:
        if product.in_stock:
            if product.price > 0:
                return product.price
            else:
                return None
        else:
            return None
    else:
        return None

# 重构后
def get_price(product):
    if not product:
        return None
    if not product.in_stock:
        return None
    if product.price <= 0:
        return None
    return product.price
```

### 3. 提取常量

```python
# 重构前
def calculate_shipping(weight):
    if weight <= 1:
        return 5.0
    elif weight <= 5:
        return 10.0
    else:
        return 20.0

# 重构后
SHIPPING_RATES = {
    'small': (1, 5.0),
    'medium': (5, 10.0),
    'large': (float('inf'), 20.0)
}

def calculate_shipping(weight):
    for max_weight, rate in SHIPPING_RATES.values():
        if weight <= max_weight:
            return rate
```

## 重构检查清单

### 重构前
- [ ] 识别了具体的坏味道
- [ ] 有测试覆盖
- [ ] 所有测试通过

### 重构中
- [ ] 每次只做一个重构
- [ ] 每步后运行测试
- [ ] 小步提交

### 重构后
- [ ] 所有测试通过
- [ ] 功能未改变
- [ ] 代码更易读
- [ ] 代码更易维护

## 禁止行为

- ❌ 重构时添加新功能
- ❌ 没有测试就重构
- ❌ 一次改太多
- ❌ 重构后不运行测试
- ❌ 重构后功能变了

## 与 TDD 的关系

```
TDD 开发新功能：
RED → GREEN → REFACTOR

重构现有代码：
测试通过 → 重构 → 测试通过
```

**重构是 TDD 的第三步**，也是持续改进代码质量的核心。
