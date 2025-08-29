import json
import os

class Task:
    def __init__(self, title, description, category):
        self.title = title            # What the task is called
        self.description = description  # Extra details about the task
        self.category = category      # Like Work, Home, School, etc.
        self.completed = False        # Is the task done yet?
        self.created_date = "Today"   # When the task was added
    
    def mark_as_done(self):
        self.completed = True         # Mark the task as finished

def save_tasks(task_list):
    # Save all your tasks into a JSON file so you don't lose them
    with open('tasks.json', 'w') as file:
        json.dump([task.__dict__ for task in task_list], file, indent=2)
    print("All tasks have been saved!")

def load_tasks():
    # Load existing tasks from the JSON file when starting program
    if not os.path.exists('tasks.json'):
        return []
    try:
        with open('tasks.json', 'r') as file:
            tasks_data = json.load(file)
            return [Task(**task) for task in tasks_data]
    except:
        return []

def display_tasks(tasks):
    if not tasks:
        print("You haven't added any tasks yet!")
        return
    print("\nHere are your tasks:")
    print("--------------------")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task.completed else "Pending"
        print(f"{index}. [{status}] {task.title} (Category: {task.category})")
        if task.description:
            print(f"   Details: {task.description}")

def add_new_task(tasks):
    print("\nLet's add a new task!")
    title = input("Task title: ").strip()
    if not title:
        print("Oops! Task title can't be empty.")
        return
    description = input("Task details (optional): ").strip()
    print("Choose a category:")
    print("1. Work")
    print("2. Home")
    print("3. School")
    print("4. Health")
    print("5. Other")
    category_choice = input("Enter 1-5 or type your own category: ").strip()
    categories = {'1': 'Work', '2': 'Home', '3': 'School', '4': 'Health', '5': 'Other'}
    category = categories.get(category_choice, category_choice if category_choice else 'General')

    task = Task(title, description, category)
    tasks.append(task)
    print(f"Task '{title}' added successfully!")

def complete_task(tasks):
    display_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter the task number you've completed: "))
        if 1 <= choice <= len(tasks):
            task = tasks[choice-1]
            if task.completed:
                print("This task is already marked as done!")
            else:
                task.mark_as_done()
                print(f"Great job! '{task.title}' is now completed.")
        else:
            print("Please enter a valid task number.")
    except:
        print("Invalid input. Please enter a number.")

def edit_task(tasks):
    display_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter the task number you want to edit: "))
        if 1 <= choice <= len(tasks):
            task = tasks[choice-1]
            print(f"Editing task '{task.title}':")
            new_title = input(f"New title (leave blank to keep '{task.title}'): ").strip()
            if new_title:
                task.title = new_title
            new_description = input(f"New details (leave blank to keep current): ").strip()
            if new_description:
                task.description = new_description
            new_category = input(f"New category (leave blank to keep '{task.category}'): ").strip()
            if new_category:
                task.category = new_category
            print("Task updated successfully!")
        else:
            print("That's not a valid task number.")
    except:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    display_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter the task number to delete: "))
        if 1 <= choice <= len(tasks):
            task = tasks[choice-1]
            confirm = input(f"Are you sure to delete '{task.title}'? (yes/no): ").strip().lower()
            if confirm == 'yes':
                tasks.pop(choice-1)
                print(f"Task '{task.title}' deleted!")
            else:
                print("Deletion canceled.")
        else:
            print("Please choose a valid task number.")
    except:
        print("Invalid input. Please enter a number.")

def show_summary(tasks):
    if not tasks:
        print("No tasks to summarize.")
        return
    total = len(tasks)
    completed = sum(1 for t in tasks if t.completed)
    pending = total - completed
    progress = completed / total * 100
    print("\nTask Summary:")
    print(f"Total tasks: {total}")
    print(f"Completed: {completed}")
    print(f"Pending: {pending}")
    print(f"Progress: {progress:.1f}%")

def menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add a new task")
    print("2. Show all tasks")
    print("3. Mark a task as done")
    print("4. Edit a task")
    print("5. Delete a task")
    print("6. Show summary")
    print("7. Save & exit")

def main():
    tasks = load_tasks()
    print("Welcome to your To-Do List!")

    while True:
        menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == '1':
            add_new_task(tasks)
        elif choice == '2':
            display_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            edit_task(tasks)
        elif choice == '5':
            delete_task(tasks)
        elif choice == '6':
            show_summary(tasks)
        elif choice == '7':
            save_tasks(tasks)
            print("Goodbye! Your tasks have been saved.")
            break
        else:
            print("Please enter a number between 1 and 7.")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
