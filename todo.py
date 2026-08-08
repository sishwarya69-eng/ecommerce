todo_list = []

task1 = {
    "time": "9:00 AM",
    "to_do": "Study Python"
}

task2 = {
    "time": "1:00 PM",
    "to_do": "Complete Assignment"
}

task3 = {
    "time": "3:00 PM",
    "to_do": "revision"
}

todo_list.append(task1)
todo_list.append(task2)
todo_list.append(task3)

for todo in todo_list:
    print("Time:", todo["time"])
    print("to_do:", todo["to_do"])
    