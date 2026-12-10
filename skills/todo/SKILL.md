---
name: todo
description: Manage a personal to-do list - add, list and complete tasks.
keywords: [todo, to-do, task, tasks, remind, reminder, checklist, add task, complete task, done]
tools: [add_todo, list_todos, complete_todo]
---
# Todo skill

## Tool guide
- `add_todo(task)`, `list_todos()`, `complete_todo(task_id)`.

## Rules
To complete a task by name, first call `list_todos` to find its id.
