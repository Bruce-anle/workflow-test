---
task_id: WF-1
status: draft
author: claude
created: 2026-03-02
backlog_ref: "N/A（测试项目）"
issue_ref: "#1"
acceptance_criteria:
  - id: AC-1
    description: "multiply(3, 4) 返回 12"
    testable: true
  - id: AC-2
    description: "divide(10, 2) 返回 5.0"
    testable: true
  - id: AC-3
    description: "divide(1, 0) 抛出 ValueError 并包含提示信息"
    testable: true
files_to_modify:
  - src/calculator.py
files_to_create: []
shared_resources: []
requires_running_services: false
conflicts_with: []
blocks: []
estimated_scope: "1 file, ~15 lines"
---

# WF-1 开发计划

## 背景
calculator.py 已有 add 和 subtract 函数。需要补充 multiply 和 divide，完善四则运算能力。这是三工具并行工作流的验证任务。

## 技术方案
在 `src/calculator.py` 末尾新增两个函数：

### multiply
- 签名：`def multiply(a: float, b: float) -> float`
- 返回 `a * b`

### divide
- 签名：`def divide(a: float, b: float) -> float`
- 除零时抛出 `ValueError("Cannot divide by zero")`
- 正常返回 `a / b`

## 注意事项
- 保持与已有函数（add/subtract）相同的代码风格和类型注解
- divide 的错误处理用 ValueError，不用 ZeroDivisionError（显式优于隐式）

## 不要做的事情
- 不要修改已有的 add 和 subtract 函数
- 不要添加额外功能（如幂运算、取模等）
- 不要修改测试文件（那是 OpenCode 的职责）
