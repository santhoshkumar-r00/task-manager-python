tasks_storage = []
task_id_counter = 1


def add_task():
    global task_id_counter
    print("\n------------ Adding Task ------------")
    
    subject = input("Enter the subject: ")
    task = input("Enter the task: ")
    priority = input("Enter priority (low, medium, high): ").lower()
    
    tasks_storage.append({
        'Subject': subject,
        'Task': task,
        'Number': task_id_counter,
        'Priority': priority
    })
    
    task_id_counter += 1
    print("✅ Task added successfully!\n")


def view_tasks():
    print("\n------------ Viewing Tasks ------------")
    
    if not tasks_storage:
        print("⚠️ Task list is empty.\n")
        return

    for task_dict in tasks_storage:
        print("\n---------------------------------")
        print(f"Number   : {task_dict['Number']}")
        print(f"Subject  : {task_dict['Subject']}")
        print(f"Task     : {task_dict['Task']}")
        print(f"Priority : {task_dict['Priority']}")
    print()


def delete_task():
    try:
        del_task = int(input("Enter the task number to delete: "))
    except ValueError:
        print("❌ Please enter a valid number.\n")
        return

    for task_dict in tasks_storage:
        if task_dict['Number'] == del_task:
            tasks_storage.remove(task_dict)
            print("✅ Task deleted successfully!\n")
            return

    print("❌ Invalid task number.\n")


def update_task():
    try:
        update_taskNumber = int(input("Enter the task number to update: "))
    except ValueError:
        print("❌ Please enter a valid number.\n")
        return

    for task_dict in tasks_storage:
        if task_dict['Number'] == update_taskNumber:
            print("\nEnter new details:")
            subject = input("New subject: ")
            task = input("New task: ")
            priority = input("New priority (low, medium, high): ").lower()

            task_dict['Subject'] = subject
            task_dict['Task'] = task
            task_dict['Priority'] = priority

            print("✅ Task updated successfully!\n")
            return

    print("❌ Invalid task number.\n")


def search_task():
    try:
        search_taskNumber = int(input("Enter the task number to search: "))
    except ValueError:
        print("❌ Please enter a valid number.\n")
        return

    for task_dict in tasks_storage:
        if task_dict['Number'] == search_taskNumber:
            print("\n------------ Task Found ------------")
            print(f"Number   : {task_dict['Number']}")
            print(f"Subject  : {task_dict['Subject']}")
            print(f"Task     : {task_dict['Task']}")
            print(f"Priority : {task_dict['Priority']}\n")
            return

    print("❌ Task not found.\n")


def main():
    while True:
        print("========= TASK MANAGER =========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Update Task")
        print("5. Search Task")
        print("6. Exit")

        try:
            n = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Please enter a valid number.\n")
            continue

        match n:
            case 1:
                add_task()
            case 2:
                view_tasks()
            case 3:
                delete_task()
            case 4:
                update_task()
            case 5:
                search_task()
            case 6:
                print("👋 Exiting Task Manager. Goodbye!")
                break
            case _:
                print("❌ Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()