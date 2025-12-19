import csv
import time

# Class
# This class stores the info for one task. Keeping tasks bundled like this makes it easier to save/load them and update their status.
class Task:
    def __init__(self, name, category, minutes, completed=False):
        self.name = name
        self.category = category
        self.minutes = minutes
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def to_list(self):
        # This will turn the task into a list so it can be written into the CSV file.
        return [self.name, self.category, str(self.minutes), str(int(self.completed))]



# To add a task.
def add_task(tasks):
    print("\n--- Add a New Task ---")
    name = input("Enter task name: ")
    category = input("Enter task category: ")



    # This will try to make sure minutes is actually a number
    try:
        minutes = int(input("Enter minutes spent (0 if new task): "))
    except ValueError:
        print("Not a number—setting minutes to 0.")
        minutes = 0


    task = Task(name, category, minutes)
    tasks.append(task)
    print("Task added!\n")

# Make sure to mark the task as complete.
def complete_task(tasks):
    print("\n--- Complete a Task ---")

    if not tasks:
        print("You don't have any tasks yet.\n")
        return


    # This will show all tasks with a checkmark for completed ones
    for i, task in enumerate(tasks):
        status = "✓" if task.completed else "✗"
        print(f"{i + 1}. {task.name} [{status}]")

    try:
        choice = int(input("Pick a task number to complete: "))
        tasks[choice - 1].mark_complete()
        print("Marked as completed!\n")
    except:
        print("That wasn't a valid choice.\n")


# This will list all the tasks. 
def show_tasks(tasks):
    print("\n--- Your Tasks ---")

    if not tasks:
        print("No tasks yet.\n")
        return

    # This will make sure to print all of the task details in a readable format
    for t in tasks:
        status = "Done" if t.completed else "Not Done"
        print(f"- {t.name} | Category: {t.category} | Minutes: {t.minutes} | {status}")
    print()




# This will generate a Pomodoro timer. 
def start_pomodoro():
    print("\n--- Pomodoro Timer ---")
    

    # This tries to get the number of minutes from the user
    try:
        minutes = int(input("Enter number of minutes: "))
    except ValueError:
        print("Invalid input. Using 1 minute by default.")
        minutes = 1


    seconds = minutes * 60
    print(f"Timer started for {minutes} minute(s). Press Ctrl+C to stop early.\n")

    try:
        while seconds > 0:
            print(f"{seconds} seconds left...", end="\r")
            time.sleep(1)
            seconds -= 1
    except KeyboardInterrupt:
        print("\nStopped early.")

    print("\nTime's up! Nice work.\n")



# This is a summary of all stats
def show_summary(tasks):
    print("\n--- Productivity Summary ---")

    if not tasks:
        print("Nothing to summarize yet.\n")
        return

    total_minutes = sum(t.minutes for t in tasks)
    completed_tasks = [t for t in tasks if t.completed]
    completion_rate = (len(completed_tasks) / len(tasks)) * 100



    # This will track all the minutes by category using a dictionary
    category_totals = {}
    for t in tasks:
        if t.category not in category_totals:
            category_totals[t.category] = t.minutes
        else:
            category_totals[t.category] += t.minutes

    print(f"Total tasks: {len(tasks)}")
    print(f"Tasks completed: {len(completed_tasks)}")
    print(f"Completion rate: {completion_rate:.2f}%")
    print(f"Total minutes logged: {total_minutes}")

    print("\nMinutes per category:")
    for cat, mins in category_totals.items():
        print(f"- {cat}: {mins} minutes")

    # Make sure total isn't equal to a negative by testing it.  
    assert total_minutes >= 0, "Minutes should never be negative."
    print()




# Save all of the tasks via CSV Files. 
def save_tasks_csv(tasks):
    with open("tasks.csv", "w", newline="") as file:
        writer = csv.writer(file)
        
        # This will write a header row just for organization
        writer.writerow(["name", "category", "minutes", "completed"])
        
        for t in tasks:
            writer.writerow(t.to_list())

    print("Tasks saved!\n")

# Load all of the tasks via CSV Files. 
def load_tasks_csv():
    tasks = []
    try:
        with open("tasks.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)  
            
            for row in reader:
                name, category, minutes, completed = row
                task_obj = Task(name, category, int(minutes), bool(int(completed)))
                tasks.append(task_obj)

        print("Loaded saved tasks.\n")

    except FileNotFoundError:
        print("No previous file found — starting fresh.\n")

    return tasks





# This is the Main Menu Loop which will keep the program running until the user quits.
def main_menu():
    tasks = load_tasks_csv()

    while True:
        print("===== SMART PRODUCTIVITY ASSISTANT =====")
        print("1. Add Task")
        print("2. Complete Task")
        print("3. View All Tasks")
        print("4. Start Pomodoro Timer")
        print("5. View Summary")
        print("6. Save Tasks")
        print("7. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            complete_task(tasks)
        elif choice == "3":
            show_tasks(tasks)
        elif choice == "4":
            start_pomodoro()
        elif choice == "5":
            show_summary(tasks)
        elif choice == "6":
            save_tasks_csv(tasks)
        elif choice == "7":
            save_tasks_csv(tasks)
            print("Goodbye!")
            break
        else:
            print("Not a valid choice. Try again.\n")







# This is the testing section 
# Uncomment the line following them to run
def run_tests():
    print("\nRunning basic tests...")

    t = Task("Study", "School", 30)
    assert t.name == "Study"
    assert t.category == "School"
    assert t.minutes == 30
    assert t.completed is False

    t.mark_complete()
    assert t.completed is True

    sample_tasks = [
        Task("HW", "School", 20, True),
        Task("Gym", "Health", 40, False),
        Task("Notes", "School", 10, True)
    ]

    total = sum(task.minutes for task in sample_tasks)
    assert total == 70  # 20 + 40 + 10

    completed = [task for task in sample_tasks if task.completed]
    assert len(completed) == 2

    print("All tests passed!\n")

# Uncomment the next line to run tests manually
#run_tests()





# To run the program 
if __name__ == "__main__":
    main_menu()