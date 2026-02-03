import os

def add_task(task):
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")


def view_tasks():
    with open("tasks.txt", "r") as f:
        tasks = f.readlines()
        if not tasks or tasks == ["Tasks:\n"]:
            print("No tasks.")
        else:
            for i, task in enumerate(tasks[1:], start=1):  # skip header
                print(f"{i}. {task.strip()}")


def mark_done(task_to_remove):
    with open("tasks.txt", "r") as file:
        tasks = file.readlines()

    found = False
    with open("tasks.txt", "w") as file:
        for task in tasks:
            if task.strip().lower() != task_to_remove.lower():
                file.write(task)
            else:
                found = True

    if found:
        print("Task removed.")
    else:
        print("Task not found.")


def main():
    print("Welcome to your to-do list!")

    if not os.path.exists("tasks.txt"):
        with open("tasks.txt", "w") as f:
            f.write("Tasks:\n")

    while True:
        
        print()
        print("Type 'exit' to quit.")
        choice = input("Would you like to 'add task', 'view tasks' or 'mark task as done': ").lower().strip()

        if choice == "exit":
            return
        
        elif choice == "add task":
            task = input("Which task do you want to do: ").strip()
            add_task(task)
            print("Task added.")
        
        elif choice == "view tasks":
            view_tasks()
        
        elif choice == "mark task as done":
            task = input("Which task is done: ").strip()
            mark_done(task)
        
        else:
            print("Wrong input.")


if __name__ == "__main__":
    main()
