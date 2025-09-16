tasks = []

while True:
    print("\n1. Add task\n2. View tasks\n3. Exit")
    choice = input("Choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == '2':
        if tasks:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        else:
            print("No tasks available.")

    elif choice == '3':
        break

    else:
        print("Invalid choice")
