tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            status = "✔ Completed" if tasks[i]["done"] else "❌ Pending"
            print(f"{i+1}. {tasks[i]['task']} [{status}]")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark as Completed")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
        print("Task added successfully!👍")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            tasks.pop(num-1)
            print("Task deleted!")
        else:
            print("Invalid number!😅")

    elif choice == "4":
        show_tasks()
        num = int(input("Enter task number to mark as completed: "))
        if 0 < num <= len(tasks):
            tasks[num-1]["done"] = True
            print("Task marked as completed!")
        else:
            print("Invalid number!😅")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!😅")