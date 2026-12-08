
def show_statistics(tasks):
    total = len(tasks)

    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    high = sum(
        1 for task in tasks
        if task.get("priority", "medium") == "high"
    )

    medium = sum(
        1 for task in tasks
        if task.get("priority", "medium") == "medium"
    )

    low = sum(
        1 for task in tasks
        if task.get("priority", "medium") == "low"
    )

    print("\n--- TASK STATISTICS ---")
    print("Total tasks:", total)
    print("Completed:", completed)
    print("Pending:", pending)
    print("High priority:", high)
    print("Medium priority:", medium)
    print("Low priority:", low)
