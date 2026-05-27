from datetime import datetime

# Author: Damsath Perera
# Date  : 21st of March 2025

tasks = []

def get_valid_input(prompt, is_priority=False, is_date=False):
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("Input cannot be empty. Please try again.")
            continue
        
        if is_priority:
            priority_input = user_input.lower()
            if priority_input not in ["high", "medium", "low"]:
                print("Invalid priority! Please enter High, Medium, or Low.")
                continue
            return priority_input.capitalize()  
        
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

from datetime import datetime

def update_task():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("Enter the task number to update: ")) - 1
        if index < 0 or index >= len(tasks):
            print("Invalid task number.")
            return
        
        current_task = tasks[index]
        
        name = input(f"Enter the new task name (current: {current_task['name']}): ").strip()
        if not name:
            name = current_task['name']  
        
        description = input(f"Enter the new task description (current: {current_task['description']}): ").strip()
        if not description:
            description = current_task['description']  
        
        priority = input(f"Enter the new task priority (High/Medium/Low, current: {current_task['priority']}): ").strip()
        if not priority:
            priority = current_task['priority']  
        elif priority.capitalize() not in ["High", "Medium", "Low"]:
            print("Invalid priority. Keeping current value.")
            priority = current_task['priority']  

        due_date = input(f"Enter the new task due date (YYYY-MM-DD, current: {current_task['due_date']}): ").strip()
        if not due_date:
            due_date = current_task['due_date']  
        else:
            try:
                
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format. Keeping current value.")
                due_date = current_task['due_date']  
        
        tasks[index] = {"name": name, "description": description, "priority": priority, "due_date": due_date}
        print(f"Task {index+1} updated successfully!")
    except ValueError:
        print("Invalid input! Please enter a valid task number.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("Enter the task number to delete: ")) - 1
        if index < 0 or index >= len(tasks):
            print("Invalid task number.")
        else:
            removed = tasks.pop(index)
            print(f"Task '{removed['name']}' deleted successfully!")
    except ValueError:
        print("Invalid input! Please enter a valid task number.")

def main():
      
    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_tasks()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("exiting task manager!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
