
from datetime import datetime


# Validate task title
def validate_task_title(title):
    if len(title.strip()) == 0:
        return False

    return True


# Validate task description
def validate_task_description(description):
    if len(description.strip()) == 0:
        return False

    return True


# Validate due date
def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except ValueError:
        return False
