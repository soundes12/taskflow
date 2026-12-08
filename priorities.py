
def set_priority(tasks, task_id, priority):
    valid_priorities = ["low", "medium", "high"]

    if priority.lower() not in valid_priorities:
        print("Invalid priority!")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["priority"] = priority.lower()
            print("Priority updated successfully!")
            return

    print("Task not found.")


def mark_completed(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print("Task marked as completed!")
            return

    print("Task not found.")


def mark_pending(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = False
            print("Task marked as pending!")
            return

    print("Task not found.")
