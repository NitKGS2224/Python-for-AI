# with open("students.txt", "w") as file:
#     file.write("Nitish , 22, Ballia\n")
#     file.write("Nit , 24 , Noida\n")
    
#     print("Students saved !")
    
#     with open("students.txt", "r") as file:
#         for line in file:
#             data = line.strip().split(",")
#             name = data[0]
#             age = data[1]
#             city = data[2]
#             print("Name:" +name + ", Age:" + age + ", City :"+city)

def add_task():
    task = input("Enter task: ")
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print("Task added!")

def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            if len(tasks) == 0:
                print("No tasks yet!")
            else:
                print("\n--- Your Tasks ---")
                for i in range(len(tasks)):
                    print(str(i+1) + ". " + tasks[i].strip())
    except FileNotFoundError:
        print("No tasks file found!")

# Menu
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        print("Goodbye!")
        break