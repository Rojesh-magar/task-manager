from tasks import  add_task, mark_done, delete_task

def test_add_task_valid():
    tasks = []
    assert add_task(tasks, "D") == True
    assert len(tasks) == 1

def test_add_task_empty():
    tasks = []
    assert add_task(tasks, "  ") == False
    assert len(tasks) == 0

def test_mark_done():
    tasks = [{"title": "Do Homework", "done": False}]
    mark_done(tasks, 1)
    assert tasks[0]["done"] == True
    assert len(tasks) == 1

def test_delete_task():
    tasks = [{"title": "Do Homework", "done": True}]
    assert delete_task(tasks, 1) == True
    assert len(tasks) == 0

def test_bad_number_for_mark():
    tasks = [{"title": "Do Homework", "done": False}]
    assert mark_done(tasks, 0) == False
    assert tasks[0]["done"] == False

def test_bad_number_for_delete():
    tasks = [{"title": "Do Homework", "done": True}]
    assert delete_task(tasks, 99) == False
    assert len(tasks) == 1