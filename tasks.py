def add_task(tasks, title):
    x = {"title": title, "done": False}
    tasks.append(x)

def show_tasks(tasks):
    if(len(tasks) == 0):
        print("No tasks added yet =)")
    else:
        for index, task in enumerate(tasks):
            if(task["done"]):
                print(f"{index + 1}. [X] {task['title']}")
            else:
                print(f"{index + 1}. [ ] {task['title']}")

def mark_done(tasks, number):
    if(number <= 0 or number > len(tasks)):
        return False    
    tasks[number-1]["done"] = True
    return True

def delete_task(tasks, number):
     if(number <= 0 or number > len(tasks)):
             return False
     del tasks[number-1]
     return True


tasks = [{"title" :"Do the dishes", "done": False}, 
            {"title" :"Take out the trash", "done": False}, 
                {"title" :"Do homework", "done": False}]


show_tasks(tasks)
add_task(tasks, "Buy milk")
show_tasks([])

mark_done(tasks, 1)
show_tasks(tasks)
mark_done(tasks, 4)
mark_done(tasks, 0)
mark_done(tasks, 99)
show_tasks(tasks)
delete_task(tasks, 1)
show_tasks(tasks)
delete_task([], 1)

print(mark_done(tasks, 1))
print(mark_done(tasks, 99))
delete_task([], 1)