---
task_id: WF-1
type: test-plan
author: qwen
created: 2026-03-02
related_dev_plan: docs/plans/WF-1-dev-plan.md
---

# WF-1 测试计划

## 概述
本测试计划覆盖 WF-1 开发计划中的所有验收标准（AC-1, AC-2, AC-3）。

## 测试用例

### AC-1: multiply 基本功能
| 用例 ID | 输入 | 期望输出 |
|---------|------|----------|
| TC-MUL-01 | multiply(3, 4) | 12 |
| TC-MUL-02 | multiply(0, 5) | 0 |
| TC-MUL-03 | multiply(-2, 3) | -6 |
| TC-MUL-04 | multiply(2.5, 4) | 10.0 |

### AC-2: divide 基本功能
| 用例 ID | 输入 | 期望输出 |
|---------|------|----------|
| TC-DIV-01 | divide(10, 2) | 5.0 |
| TC-DIV-02 | divide(0, 5) | 0.0 |
| TC-DIV-03 | divide(-10, 2) | -5.0 |
| TC-DIV-04 | divide(7, 2) | 3.5 |

### AC-3: divide 除零错误处理
| 用例 ID | 输入 | 期望行为 |
|---------|------|----------|
| TC-DIV-ZERO-01 | divide(1, 0) | 抛出 ValueError，消息包含 "Cannot divide by zero" |
| TC-DIV-ZERO-02 | divide(0, 0) | 抛出 ValueError，消息包含 "Cannot divide by zero" |
| TC-DIV-ZERO-03 | divide(-5, 0) | 抛出 ValueError，消息包含 "Cannot divide by zero" |

## 执行方式
运行 `python -m pytest tests/` 执行所有测试。
