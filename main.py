from tasks import add_task, show_tasks, mark_done, delete_task, save_tasks, load_tasks

tasks = load_tasks("lists.json")
while True:
    print("=== Task Manager ===")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Mark task done")
    print("4. Delete task")
    print("5. Quit")

    try:
        x = int(input("Choose: "))
        if x == 1:
            title = input("Enter task: ")
            if(add_task(tasks, title)):
                save_tasks(tasks, "lists.json")
                print("Task added successfully")
            else:
                print("Please enter a valid task")            
        elif x == 2:
            show_tasks(tasks)
        elif x == 3:
            number = int(input("Enter task number: "))
            if mark_done(tasks, number):
                print("Task marked successfully")
                save_tasks(tasks, "lists.json")
            else:
                print("Marking failed. Task doesn't exist.")
        elif x == 4:
            number = int(input("Enter task number: "))
            if delete_task(tasks, number):
                print("Task deleted successfully")
                save_tasks(tasks, "lists.json")
            else:
                print("Task deletion failed. Task doesn't exist")
        elif x == 5:
            save_tasks(tasks, "lists.json")
            break
        else:
            print("Please enter a valid number")
    except ValueError:
        print("Please enter a valid number.")
    
