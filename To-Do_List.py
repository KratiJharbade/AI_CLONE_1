tasks = []  # empty list to store tasks

def show_tasks():
    if not tasks:
        print("\n✅ No tasks available.\n")
    else:
        print("\n📋 Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    print()

while True:
    print("---- To-Do List ----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("✅ Task added!\n")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        if tasks:
            task_num = int(input("Enter task number to delete: "))
            if 0 < task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"🗑️ Removed task: {removed}\n")
            else:
                print("❌ Invalid task number!\n")

    elif choice == "4":
        print("👋 Goodbye! Your To-Do List is closed.")
        break

    else:
        print("❌ Invalid choice, try again!\n")