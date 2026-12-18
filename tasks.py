def add_task(tasks, title):
    x = {"title": title, "done": False}
    tasks.append(x)

tasks = [{"title" :"Do the dishes", "done": True}, 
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

def f(items):
    items = items + ["x"]

stuff = []
f(stuff)
print(stuff)