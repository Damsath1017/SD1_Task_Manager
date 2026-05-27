#Author : Damsath perera
#Date   : 17th April 2025

import json
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# Task class to represent each task
class Task:
    def __init__(self, name, description, priority, due_date):
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date

    def to_dict(self):
        return {
            'name': self.name,
            'description': self.description,
            'priority': self.priority,
            'due_date': self.due_date
        }

# TaskManager class to handle JSON file operations and task filtering/sorting
class TaskManager:
    def __init__(self, json_file='tasks.json'):
        self.tasks = []
        self.json_file = json_file
        self.load_tasks_from_json()

    def load_tasks_from_json(self):
        try:
            with open(self.json_file, 'r') as file:
                data = json.load(file)
                self.tasks = [Task(**task) for task in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []

    def get_filtered_tasks(self, name_filter=None, priority_filter=None, due_date_filter=None):
        filtered = self.tasks
        if name_filter:
            filtered = [task for task in filtered if name_filter.lower() in task.name.lower()]
        if priority_filter and priority_filter != "All":
            filtered = [task for task in filtered if task.priority.lower() == priority_filter.lower()]
        if due_date_filter:
            filtered = [task for task in filtered if due_date_filter == task.due_date]
        return filtered

    def sort_tasks(self, tasks, sort_key='name', reverse=False):
        if sort_key == 'priority':
            priority_order = {'high': 1, 'medium': 2, 'low': 3}
            return sorted(tasks, key=lambda task: priority_order.get(task.priority.lower(), 4), reverse=reverse)
        elif sort_key == 'due_date':
            return sorted(tasks, key=lambda task: datetime.strptime(task.due_date, '%Y-%m-%d'), reverse=reverse)
        else:
            return sorted(tasks, key=lambda task: getattr(task, sort_key).lower(), reverse=reverse)

# TaskManagerGUI class to build the Tkinter GUI
class TaskManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.task_manager = TaskManager()
        self.sort_order = {}
        self.setup_gui()
        self.populate_tree()

    def setup_gui(self):
        title_label = ttk.Label(self.root, text="Personal Task Manager", font=("Arial", 18, "bold"))
        title_label.pack(pady=10)

        filter_frame = ttk.Frame(self.root)
        filter_frame.pack(padx=10, pady=5)

        ttk.Label(filter_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(filter_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(filter_frame, text="Priority:").grid(row=0, column=2, padx=5, pady=5)
        self.priority_combo = ttk.Combobox(filter_frame, values=["All", "High", "Medium", "Low"], state="readonly")
        self.priority_combo.set("All")
        self.priority_combo.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(filter_frame, text="Due Date (YYYY-MM-DD):").grid(row=0, column=4, padx=5, pady=5)
        self.due_date_entry = ttk.Entry(filter_frame)
        self.due_date_entry.grid(row=0, column=5, padx=5, pady=5)

        ttk.Button(filter_frame, text="Filter", command=self.apply_filter).grid(row=0, column=6, padx=10, pady=5)

        columns = ("name", "description", "priority", "due_date")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.capitalize(), command=lambda c=col: self.sort_tasks(c))
            self.tree.column(col, width=150)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def populate_tree(self, tasks=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        tasks = tasks if tasks else self.task_manager.tasks
        for task in tasks:
            self.tree.insert("", tk.END, values=(task.name, task.description, task.priority, task.due_date))

    def apply_filter(self):
        name = self.name_entry.get()
        priority = self.priority_combo.get()
        due_date = self.due_date_entry.get()
        filtered = self.task_manager.get_filtered_tasks(name, priority, due_date)
        self.populate_tree(filtered)

    def sort_tasks(self, sort_key):
        current = self.task_manager.get_filtered_tasks(
            self.name_entry.get(), self.priority_combo.get(), self.due_date_entry.get()
        )
        self.sort_order[sort_key] = not self.sort_order.get(sort_key, False)
        sorted_tasks = self.task_manager.sort_tasks(current, sort_key, self.sort_order[sort_key])
        self.populate_tree(sorted_tasks)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerGUI(root)
    root.mainloop()
