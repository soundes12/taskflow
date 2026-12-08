
from tasks import tasks, add_task, show_tasks, delete_task
from priorities import set_priority, mark_completed, mark_pending
from database import create_table, save_tasks, load_tasks
from statistics import show_statistics


def main():
    create_table()

    tasks.clear()
    tasks.extend(load_tasks())

    while True:
        print("\n===== TASKFLOW =====")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Delete task")
        print("4. Set task priority")
        print("5. Mark task as completed")
        print("6. Mark task as pending")
        print("7. Show statistics")
        print("0. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
            save_tasks(tasks)

        elif choice == "2":
            show_tasks()

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID: "))
                delete_task(task_id)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                priority = input("Enter priority (low/medium/high): ")
                set_priority(tasks, task_id, priority)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            try:
                task_id = int(input("Enter task ID: "))
                mark_completed(tasks, task_id)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "6":
            try:
                task_id = int(input("Enter task ID: "))
                mark_pending(tasks, task_id)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "7":
            show_statistics(tasks)

        elif choice == "0":
            print("Thank you for using TaskFlow!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
