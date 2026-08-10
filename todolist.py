todo_list = []

while True:
    task = input("enter your task ('done' to stop): ")

    if task.lower() == "done":
        break


    time = input("enter time: ")

    todo = {
        "time": time,
        "task": task
    }

    todo_list.append(todo)

print("\nYour To-Do List:")

for todo in todo_list:
    print(todo)