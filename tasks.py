import json

def add_task(tasks, title):
    if(title.strip() == ""):
         return False
    else:
        x = {"title": title, "done": False}
        tasks.append(x)
        return True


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


def save_tasks(tasks, filename):
    with open(filename, "w") as f:
        json.dump(tasks, f)

def load_tasks(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
            return []
