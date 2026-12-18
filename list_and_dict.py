tasks = [{"title" :"Do the dishes", "done": True}, 
            {"title" :"Take out the trash", "done": False}, 
                {"title" :"Do homework", "done": False}]
for task in tasks:
    print(task["title"])

tasks[1]["done"] = True

for task in tasks:
    if(task["done"]):
        print(f"[X] {task['title']}")
    else:
        print(f"[ ] {task['title']}")
    