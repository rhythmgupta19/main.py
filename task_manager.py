

import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    tasks.append({"description": description, "done": False})
    save_tasks(tasks)

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for idx, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else "✗"
        print(f"{idx}. [{status}] {task['description']}")

def mark_done(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("Task marked as done.")
    else:
        print("Invalid task number.")


from task_manager import add_task, list_tasks, mark_done

def show_menu():
    print("\n--- Task Manager ---")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark task as done")
    print("4. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter choice: ")

        match choice:
            case "1":
                desc = input("Enter task description: ")
                add_task(desc)
            case "2":
                list_tasks()
            case "3":
                try:
                    idx = int(input("Enter task number to mark as done: ")) - 1
                    mark_done(idx)
                except ValueError:
                    print("Please enter a valid number.")
            case "4":
                print("Bye!")
                break
            case _:
                print("Invalid choice.")

if __name__ == "__main__":
    main()
# This code is a simple task manager that allows users to add, list, and mark tasks as done.
# It uses JSON to store tasks in a file and provides a command-line interface for interaction.