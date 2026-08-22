# Task Tracker CLI 🚀

A simple Command Line Interface (CLI) application built with Python to track tasks and manage a to-do list. This is my first backend development project!

## Features
- Add, update, and delete tasks
- Mark tasks as `in-progress` or `done`
- List all tasks or filter them by status
- Automatically stores data locally in a JSON file

## How to Run It
Open your terminal and use the following commands:

**Add a task:**
`python main.py add "Buy groceries"`

**Update a task:**
`python main.py update 1 "Buy groceries and cook dinner"`

**Delete a task:**
`python main.py delete 1`

**Mark task status:**
`python main.py mark-in-progress 1`
`python main.py mark-done 1`

**List tasks:**
`python main.py list`
`python main.py list done`
`python main.py list todo`
