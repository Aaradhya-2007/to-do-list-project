tasks = []

menu = """
1. Add task
2. View tasks
3. Remove task
4. Exit
"""

while True:
    print(menu)
    choice = input("Please make a choice => ")

  
    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added!")


    elif choice == "2":
        print("Here are your current tasks:")

        if not tasks:
            print("No tasks yet!")
        else:
            for index in range(len(tasks)):
                print(index + 1, ".", tasks[index])


    elif choice == "3":
        print("Select the task you wish to remove:")

        if not tasks:
            print("No tasks yet!")
        else:
            for index in range(len(tasks)):
                print(index + 1, ".", tasks[index])

            num = int(input("Enter task number to remove: "))
            index = num - 1
            tasks.pop(index)
            print("Selected task removed.")

    
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid input. Please choose again.")
