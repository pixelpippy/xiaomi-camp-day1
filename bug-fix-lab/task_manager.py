# task_manager.py — 简单任务管理器
# 约 50 行，包含 2 个预埋 Bug，用于 S5 Bug 修复教学

"""
添加一个任务到任务列表，按优先级排序

Bug 1（教师演示）：priority 传入字符串（如 "high"）时排序异常
  - 根因：缺少 int(priority) / float(priority) 类型转换
  - 修复：priority_num = int(priority)

Bug 2（学生练习）：title 为空字符串时 trim() 边界问题
  - 根因：缺少非空校验
  - 修复：if not title or title.strip() == '': raise ValueError(...)

Args:
    tasks: 当前任务列表
    title: 任务标题
    priority: 优先级（数字越大越优先，支持传入字符串形式的数字）

Returns:
    更新后的任务列表（按优先级降序）
"""

from datetime import datetime, timezone


def add_task(tasks, title, priority):
    # ===== Bug 2 位置：缺少 title 非空校验 =====
    # 修复：取消下面两行的注释
    if not title or title.strip() == '':
        raise ValueError('addTask: title 不能为空')

    trimmed_title = title.strip()

    # ===== Bug 1 位置：缺少 priority 类型转换 =====
    # 修复：取消下面一行的注释
    priority_num = int(priority)

    new_task = {
        'title': trimmed_title,
        'priority': priority_num,      # Bug 1: 应该用 priority_num
        'created_at': datetime.now(timezone.utc).isoformat(),
    }

    tasks.append(new_task)

    # 按优先级降序排列
    tasks.sort(key=lambda t: t['priority'], reverse=True)

    return tasks


def list_tasks(tasks):
    """列出所有任务"""
    return list(tasks)


def filter_by_priority(tasks, min_priority):
    """按优先级过滤任务"""
    return [t for t in tasks if t['priority'] >= min_priority]
