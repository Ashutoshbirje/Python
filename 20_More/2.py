todo = []
def add(x): return todo.append(x)
def remove(x): return todo.pop(x - 1) if 0 <= x - 1 < len(todo) else None
def update(x, y): return todo.__setitem__(x - 1, y) if 0 <= x - 1 < len(todo) else None
print("*********Welcome ********")
while True:
    print("1) Add Task")
    print("2) Remove Task")
    print("3) Update Task")
    print("4) Exit")
    choice=int(input("Enter: "))
    match choice:
        case 1:
            str1 = input("Enter task: ")
            add(str1)
            print("Task added successfully!!")
        case 2:
            num = int(input("Enter the number of the task to remove: "))
            if remove(num) is not None:
                print("Task removed successfully!!")
            else:
                print("Invalid task number. Task not removed.")
        case 3:
            num1 = int(input("Enter the number of the task to update: "))
            str2 = input("Enter the task to update: ")
            if update(num1, str2) is not None:
                print("Task updated successfully!!")
            else:
                print("Invalid task number. Task not updated.")
        case 4:
            print("Exit")
            break
        case _:
            print("NOT FOUND")

    print("\nYour Tasks:")
    for i, task in enumerate(todo):
        if todo:
            print(f"{i+1}.", task)
    print("")
