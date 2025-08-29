import json

class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def mark_completed(self):
        self.completed = True


def save_tasks(tasks):
    #Save tasks to JSON file
    with open('tasks.json', 'w') as f:
        json.dump([task.__dict__ for task in tasks], f, indent=4)


def load_tasks():
    #Load tasks from JSON file
    try:
        with open('tasks.json', 'r') as f:
            tasks_data = json.load(f)
            return [Task(**data) for data in tasks_data]
    except FileNotFoundError:
        return []


def add_task(tasks):
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    category = input("Enter task category: ")
    task = Task(title, description, category)
    tasks.append(task)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task.completed else "Pending"
        print(f"{i}. [{status}] {task.title} (Category: {task.category})")
        print(f"   Description: {task.description}")


def mark_task_completed(tasks):
    if not tasks:
        print("No tasks to mark as completed.")
        return
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to mark as completed: "))
        if 1 <= index <= len(tasks):
            tasks[index - 1].mark_completed()
            print(f"Task '{tasks[index - 1].title}' marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to delete: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            print(f"Task '{removed.title}' deleted successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def edit_task(tasks):
    if not tasks:
        print("No tasks to edit.")
        return
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to edit: "))
        if 1 <= index <= len(tasks):
            task = tasks[index - 1]
            print(f"Editing Task: {task.title}")
            new_title = input("Enter new title (leave blank to keep current): ")
            new_description = input("Enter new description (leave blank to keep current): ")
            new_category = input("Enter new category (leave blank to keep current): ")

            if new_title:
                task.title = new_title
            if new_description:
                task.description = new_description
            if new_category:
                task.category = new_category

            print("Task updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()
    while True:
        print("Personal To-Do List Menu")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Save and Exit")

        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            edit_task(tasks)
        elif choice == '5':
            delete_task(tasks)
        elif choice == '6':
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()

            
