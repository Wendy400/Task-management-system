# Task Management System

## Project Description

The Task Management System is a Python-based application developed to help users organize their tasks and track their progress.

The application allows users to add new tasks, mark tasks as completed, view pending tasks, and calculate their overall task completion progress.

This project demonstrates the use of Python functions, modules, packages, dictionaries, lists, loops, conditional statements, and input validation.

## Features

- **Add Tasks:** Add new tasks with a title, description, and due date.
- **Mark Tasks as Complete:** Update the completion status of an existing task.
- **View Pending Tasks:** Display tasks that have not yet been completed.
- **Track Progress:** Calculate the percentage of completed tasks.
- **Input Validation:** Validate task titles, descriptions, and due dates to prevent invalid entries.
- **Interactive Menu:** Navigate through the application using a simple menu-driven interface.

## Project Structure

```text
TaskManagement/
│
├── main.py
│
└── task_manager/
    ├── __init__.py
    ├── task_utils.py
    └── validation.py
```

## Technologies Used

- Python 3
- Visual Studio Code

## How to Run the Project

### 1. Clone the repository

```bash
git clone 
```

### 2. Navigate into the project directory

```bash
cd TaskManagement
```

### 3. Run the application

```bash
python3 main.py
```

## How to Use the Application

After running the program, an interactive menu will appear:

```text
Task Management System

1. Add Task
2. Mark Task as Complete
3. View Pending Tasks
4. View Progress
5. Exit
```

Enter the corresponding number to select an operation.

When adding a task, provide:
- Task title
- Task description
- Due date (YYYY-MM-DD)

The application validates the information before adding the task.

## Python Concepts Demonstrated

| Concept | Application |
|---|---|
| Functions | Reusable operations for managing tasks |
| Lists | Store multiple tasks |
| Dictionaries | Represent individual tasks |
| Modules | Organize code into separate Python files |
| Packages | Group related modules inside TaskManager |
| Imports | Access functions from other modules |
| Conditional Statements | Control menu options and validation |
| Loops | Keep the application running |
| Exception Handling | Handle invalid date formats and menu inputs |
| Input Validation | Check user-provided information |

## Data Structure

Tasks are stored as a list of dictionaries.

Each dictionary represents an individual task with the following attributes:

```python
{
    "title": "Learn Python",
    "description": "Practice Python functions",
    "due_date": "2026-12-05",
    "completed": False
}
```

The `completed` attribute uses a Boolean value to indicate whether a task is pending (`False`) or completed (`True`).

## Progress Calculation

The application calculates task completion progress using:

```text
Progress = (Completed Tasks / Total Tasks) × 100
```

If there are no tasks, the progress is returned as 0%.

## Limitations

- Tasks are stored in memory and are lost when the program exits.
- The application currently runs through a command-line interface.
- Tasks are not stored in a database or external file.


## License

This project is intended for educational and learning purposes.
