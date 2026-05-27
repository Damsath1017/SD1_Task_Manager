from datetime import datetime
import json

# Author: Damsath Perera
# Date  : 17th of April 2025

tasks = []


def get_valid_input(prompt, is_priority=False, is_date=False):
    while True:
        user_input = input(prompt).strip()

        if not user_input:
            print("Input cannot be empty. Please try again.")
            continue

        if is_priority:
            if user_input.lower() not in ["high", "medium", "low"]:
                print("Invalid priority! Please enter High, Medium, or Low.")
                continue
            return user_input.capitalize()

        if is_date:
            try:
                datetime.strptime(user_input, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format! Please enter in YYYY-MM-DD.")
                continue

        return user_input


def add_tasks():
    name = get_valid_input("Enter the task name: ")
    description = get_valid_input("Enter the task description: ")
    priority = get_valid_input("Enter the task priority (High/Medium/Low): ", is_priority=True)
    due_date = get_valid_input("Enter the task due date (YYYY-MM-DD): ", is_date=True)

    tasks.append({"name": name, "description": description, "priority": priority, "due_date": due_date})
    print(f"Task '{name}' added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nTask List:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']} - Priority: {task['priority']} - Due date: {task['due_date']}")


def update_task():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("Enter the task number to update: ")) - 1
        if not (0 <= index < len(tasks)):
            print("Invalid task number.")
            return

        current_task = tasks[index]

        name = input(f"Enter new name (current: {current_task['name']}): ").strip() or current_task['name']
        description = input(f"Enter new description (current: {current_task['description']}): ").strip() or current_task['description']

        priority_input = input(f"Enter new priority (High/Medium/Low, current: {current_task['priority']}): ").strip()
        if priority_input:
            priority = priority_input.capitalize() if priority_input.capitalize() in ["High", "Medium", "Low"] else current_task['priority']
        else:
            priority = current_task['priority']

        due_input = input(f"Enter new due date (YYYY-MM-DD, current: {current_task['due_date']}): ").strip()
        try:
            due_date = datetime.strptime(due_input, "%Y-%m-%d").strftime("%Y-%m-%d") if due_input else current_task['due_date']
        except ValueError:
            print("Invalid date format. Keeping current due date.")
            due_date = current_task['due_date']

        tasks[index] = {"name": name, "description": description, "priority": priority, "due_date": due_date}
        print("Task updated successfully!")

    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("Enter the task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Task '{removed['name']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")

# save task to json
def save_tasks():
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)
        print("Tasks saved to 'tasks.json'.")
    except IOError:
        print("Error saving tasks to JSON file.")

# load task from json
def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
        print("Tasks loaded from 'tasks.json'.")
    except FileNotFoundError:
        print("No saved tasks found.")
    except json.JSONDecodeError:
        print("Invalid or corrupted tasks.json file.")


def main():
    load_tasks()
    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Save and Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_tasks()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            save_tasks()
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select from 1 to 5.")


if __name__ == "__main__":
    main()
