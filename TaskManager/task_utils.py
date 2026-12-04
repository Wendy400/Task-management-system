from datetime import datetime

# Import validation functions
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
     # Validate the information
    if not validate_task_title(title):
        print("Error: Task title cannot be empty.")
        return

    if not validate_task_description(description):
        print("Error: Task description cannot be empty.")
        return

    if not validate_due_date(due_date):
        print("Error: Invalid date. Use YYYY-MM-DD.")
        return

    # Create a task dictionary
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    # Add the task to the list
    tasks.append(task)

    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
     if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    
     else:
        print("Invalid task number.")

    
     print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
     pending_tasks = []

     for index, task in enumerate(tasks):

        if not task["completed"]:
            pending_tasks.append((index, task))

     if len(pending_tasks) == 0:
        print("No pending tasks.")
        return

     print("\nPending Tasks:")

     for index, task in pending_tasks:
        print(f"\nTask {index + 1}")
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Due Date:", task["due_date"])

    

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    progress = (completed_tasks / len(tasks)) * 100
    
    return progress