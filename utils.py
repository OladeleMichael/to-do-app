tasks = []

def addTask():
    task = input("Please enter a task:")
    tasks.append(task)
    print(f"Task '{task}' has been added successfully!")
    print(f"list of in tasks >>>>>>> {tasks} ")

def listTasks():
    if not tasks:
        print("You have no tasks currently!")
    else:
        print("List of tasks:")
        for index, task in enumerate(tasks, 1):
            print(f"Task #{index}. {task}")
def editTask():
    print (f"Which task would you like to edit?")
    print (listTasks())
    taskToEdit = int(input("Please enter the number of the task you want to edit: "))
    selected = tasks[taskToEdit]
    print(f"Task number you choose is {taskToEdit}")
    if taskToEdit >= 0 and taskToEdit < len(tasks):
        newTask = input("Please enter the new task: ")
        tasks[taskToEdit] = newTask
        print(f"Changing task from '{selected}' to '{newTask}'")
        print(f"Task '{taskToEdit}' has been edited successfully!")
    else:
        print(f"Task '{taskToEdit}' was not found!")

def deleteTask():
    try:
        taskToDelete = int(input("Please enter the number of the task you want to delete: "))
        if taskToDelete >=0 and taskToDelete < len(tasks):
            tasks.pop(taskToDelete)
            print(f"Task '{taskToDelete}' has been deleted successfully!")
        else:
            print(f"Task '{taskToDelete}' was not found!")
    except ValueError:
        print("Invalid input, please try again!")
        

    # print("List of tasks:")
    # for task in tasks:
    #     print(task)
    # task = input("Please enter a task:")
    # tasks.remove(task)
    # print(f"Task '{task}' has been deleted successfully!")

