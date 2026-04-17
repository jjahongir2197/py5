tasks = []

def add_task(task):
    tasks.append(task)

def remove_task(index):
    if index < len(tasks):
        tasks.pop(index)

def show_tasks():
    for i in range(len(tasks)):
        print(i, "-", tasks[i])


while True:
    print("1 Add")
    print("2 Remove")
    print("3 Show")
    print("4 Exit")

    ch = input("Choose: ")

    if ch == "1":
        t = input("Task: ")
        add_task(t)

    elif ch == "2":
        show_tasks()
        ind = int(input("Index: "))
        remove_task(ind)

    elif ch == "3":
        show_tasks()

    elif ch == "4":
        break
