from utils import addTask, deleteTask, listTasks, editTask


if __name__ == "__main__":
    #Create a loop to run the app
    print ("Welcome to the to do list app : )")
    while True:
        print("\n")
        print("Please select one of the following")
        print("----------------------------------")
        print("1. Add a new task")
        print("2. Delete a task")
        print("3. List tasks")
        print("4. Edit task")
        print("5. Quit")


        choice = input("Enter your choice > ")

        if (choice == "1"):
            addTask() 
        elif (choice == "2"):
            deleteTask()
        elif (choice == "3"):
            listTasks()
        elif (choice == "4"):
            editTask()
        elif (choice == "5"):
            break
        else:
            print("Invalid input, please try again!")

print ("Goodbye 👋")

