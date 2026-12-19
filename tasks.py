def add_task(tasks, title):
    x = {"title": title, "done": False}
    tasks.append(x)

tasks = [{"title" :"Do the dishes", "done": False}, 
            {"title" :"Take out the trash", "done": False}, 
                {"title" :"Do homework", "done": False}]

def show_tasks(tasks):
    if(len(tasks) == 0):
        print("No tasks added yet =)")
    else:
        for index, task in enumerate(tasks):
            if(task["done"]):
                print(f"{index + 1}. [X] {task['title']}")
            else:
                print(f"{index + 1}. [ ] {task['title']}")

show_tasks(tasks)
add_task(tasks, "Do bitches")
show_tasks([])

def mark_done(tasks, number):
    if(number <= 0 or number > len(tasks)):
        print("Task doesn't exist =)")
    elif(number > len(tasks)):
        print("Task doesn't exist =)")
    else:
        tasks[number-1]["done"] = True

def delete_task(tasks, number):
     if(number <= 0):
           print("Task doesn't exist =)")
     elif(number > len(tasks)):
           print("Task doesn't exist =)")
     else:
           del tasks[number-1]



mark_done(tasks, 1)
show_tasks(tasks)
mark_done(tasks, 4)
mark_done(tasks, 0)
mark_done(tasks, 99)
show_tasks(tasks)
delete_task(tasks, 1)
show_tasks(tasks)
delete_task([], 1)