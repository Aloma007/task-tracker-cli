import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


# ==========================================
# FILE HANDLING HELPERS
# ==========================================

def load_tasks():
    """Reads tasks from the JSON file."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    """Writes tasks to the JSON file."""
    with open(FILE_NAME, 'w') as file:
        json.dump(tasks, file, indent=4)


def get_time():
    """Returns current time as an ISO string."""
    return datetime.now().isoformat()


# ==========================================
# TASK ACTIONS
# ==========================================

def add_task(description):
    tasks = load_tasks()
    new_id = max((task["id"] for task in tasks), default=0) + 1
    now = get_time()

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {new_id})")


def update_task(task_id, new_description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully.")
            return
    print(f"Error: Task (ID: {task_id}) not found.")


def delete_task(task_id):
    tasks = load_tasks()
    initial_length = len(tasks)
    tasks = [task for task in tasks if task["id"] != task_id]

    if len(tasks) < initial_length:
        save_tasks(tasks)
        print(f"Task {task_id} deleted successfully.")
    else:
        print(f"Error: Task (ID: {task_id}) not found.")


def mark_task(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}.")
            return
    print(f"Error: Task (ID: {task_id}) not found.")


def list_tasks(status_filter=None):
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    printed_count = 0
    for task in tasks:
        if status_filter and task["status"] != status_filter:
            continue

        print(f"[ID: {task['id']}] {task['description']} | Status: {task['status']} | Created: {task['createdAt']}")
        printed_count += 1

    if printed_count == 0 and status_filter:
        print(f"No tasks found with status: '{status_filter}'")


# ==========================================
# COMMAND ROUTER
# ==========================================

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [arguments]")
        sys.exit(1)

    command = sys.argv[1]

    try:
        if command == "add":
            add_task(sys.argv[2])

        elif command == "update":
            update_task(int(sys.argv[2]), sys.argv[3])

        elif command == "delete":
            delete_task(int(sys.argv[2]))

        elif command == "mark-in-progress":
            mark_task(int(sys.argv[2]), "in-progress")

        elif command == "mark-done":
            mark_task(int(sys.argv[2]), "done")

        elif command == "list":
            if len(sys.argv) == 3:
                list_tasks(sys.argv[2])
            else:
                list_tasks()
        else:
            print(f"Unknown command: {command}")

    except IndexError:
        print("Error: Missing arguments for the command.")
    except ValueError:
        print("Error: Task ID must be a number.")