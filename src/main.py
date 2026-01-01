import sys
from typing import List, Optional

class Task:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed

tasks: List[Task] = []
next_id = 1

def add_task(title: str, description: str = "") -> None:
    global next_id
    if not title:
        print("Error: Title cannot be empty.")
        return
    task = Task(id=next_id, title=title, description=description)
    tasks.append(task)
    next_id += 1
    print(f"Task '{title}' added successfully.")

def view_tasks() -> None:
    if not tasks:
        print("No tasks to show.")
        return
    for task in tasks:
        status = "[✓]" if task.completed else "[ ]"
        print(f"{status} {task.id}. {task.title}")

def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> None:
    task = find_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    print(f"Task {task_id} updated successfully.")

def delete_task(task_id: int) -> None:
    task = find_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    tasks.remove(task)
    print(f"Task {task_id} deleted successfully.")

def toggle_task_status(task_id: int) -> None:
    task = find_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    task.completed = not task.completed
    status = "completed" if task.completed else "pending"
    print(f"Task {task_id} marked as {status}.")

def find_task_by_id(task_id: int) -> Optional[Task]:
    for task in tasks:
        if task.id == task_id:
            return task
    return None

def print_menu():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete / Incomplete")
    print("6. Exit")

def handle_add_task():
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")
    add_task(title, description)

def handle_update_task():
    try:
        task_id = int(input("Enter task ID to update: "))
        title = input("Enter new title (leave blank to keep current): ")
        description = input("Enter new description (leave blank to keep current): ")
        
        update_task(task_id, title if title else None, description if description else None)
    except ValueError:
        print("Error: Invalid task ID.")

def handle_delete_task():
    try:
        task_id = int(input("Enter task ID to delete: "))
        delete_task(task_id)
    except ValueError:
        print("Error: Invalid task ID.")

def handle_toggle_task_status():
    try:
        task_id = int(input("Enter task ID to toggle status: "))
        toggle_task_status(task_id)
    except ValueError:
        print("Error: Invalid task ID.")

def main():
    print("Welcome to the Task Manager!")
    
    while True:
        print_menu()
        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                handle_add_task()
            elif choice == 2:
                view_tasks()
            elif choice == 3:
                handle_update_task()
            elif choice == 4:
                handle_delete_task()
            elif choice == 5:
                handle_toggle_task_status()
            elif choice == 6:
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
