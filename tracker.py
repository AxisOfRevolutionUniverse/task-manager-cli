import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        try:
            with open(FILENAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

def show_menu():
    print("\n--- Task Manager CLI ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Exit")

def main():
    global tasks
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            if not tasks:
                print("\nNo tasks found.")
            else:
                print("\n--- Your Tasks ---")
                for index, task in enumerate(tasks, start=1):
                    status = "✓" if task["completed"] else " "
                    print(f"{index}. [{status}] {task['title']}")
        elif choice == '2':
            task_title = input("\nEnter the task description: ").strip()
            if task_title:
                tasks.append({"title": task_title, "completed": False})
                save_tasks(tasks)
                print(f"\nTask '{task_title}' added successfully!")
            else:
                print("\nTask description cannot be empty.")
        elif choice == '3':
            if not tasks:
                print("\nNo tasks to mark as complete.")
            else:
                try:
                    task_num = int(input("\nEnter the task number to mark as complete: "))
                    if 1 <= task_num <= len(tasks):
                        tasks[task_num - 1]["completed"] = True
                        save_tasks(tasks)
                        print(f"\nTask {task_num} marked as complete!")
                    else:
                        print("\nInvalid task number.")
                except ValueError:
                    print("\nPlease enter a valid number.")
        elif choice == '4':
            if not tasks:
                print("\nNo tasks to delete.")
            else:
                try:
                    task_num = int(input("\nEnter the task number to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed_task = tasks.pop(task_num - 1)
                        save_tasks(tasks)
                        print(f"\nTask '{removed_task['title']}' deleted successfully!")
                    else:
                        print("\nInvalid task number.")
                except ValueError:
                    print("\nPlease enter a valid number.")
        elif choice == '5':
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()