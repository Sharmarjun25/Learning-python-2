print("Welcome to Simple To-Do List!")
file = open("todo.txt", "a")
file.close()
file = open("todo.txt", "r")
tasks = file.readlines()
file.close()

while True:
    print("\nChoose an option:")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":  # Add task
        task = input("Enter your task: ")
        tasks.append(f"{task},Pending\n")
        file = open("todo.txt", "a")
        file.write(f"{task},Pending\n")
        file.close()
        print("Task added!")

    elif choice == "2":  # View tasks
        if not tasks:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                name, status = task.strip().split(",")
                print(f"{i}. {name} ({status})")

    elif choice == "3":  # Complete task
        if not tasks:
            print("No tasks to complete!")
        else:
            for i, task in enumerate(tasks, 1):
                name, status = task.strip().split(",")
                print(f"{i}. {name} ({status})")

            task_num = input("Enter task number to mark complete: ")
            if task_num.isdigit():
                task_num = int(task_num) - 1
                if 0 <= task_num < len(tasks):
                    name, _ = tasks[task_num].strip().split(",")
                    tasks[task_num] = f"{name},Completed\n"
                    file = open("todo.txt", "w")
                    file.writelines(tasks)
                    file.close()
                    print("Task marked as completed!")
                else:
                    print("Invalid task number!")
            else:
                print("Please enter a valid number!")

    elif choice == "4": 
        if not tasks:
            print("No tasks to delete!")
        else:
            for i, task in enumerate(tasks, 1):
                name, status = task.strip().split(",")
                print(f"{i}. {name} ({status})")

            task_num = input("Enter task number to delete: ")
            if task_num.isdigit() and 0 < int(task_num) <= len(tasks):
                del tasks[int(task_num) - 1]
                file = open("todo.txt", "w")
                file.writelines(tasks)
                file.close()
                print("Task deleted!")
            else:
                print("Invalid task number!")

    elif choice == "5": 
        print("Exited successfully")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
    

    # The code is a simple To-Do List application that allows users to add, view, complete, and delete tasks.
    
