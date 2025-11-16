# Homework Prioritizer Program

# Step 1: Store tasks
tasks = [
    {"name": "Complete practice tests for Chapter 6 (Precalc)", "priority": "HIGH"},
    {"name": "Set up meeting with Lit teacher", "priority": "MEDIUM"},
    {"name": "Complete Monday reading for Lit class", "priority": "MEDIUM"},
    {"name": "Follow up with group on final project", "priority": "LOW"},
    {"name": "Make-up missed Precalc work from Friday", "priority": "HIGH"},
    {"name": "Complete Precalc 6.2 homework (maybe 6.3)", "priority": "HIGH"},
]

# Priority order
priority_order = {"HIGH": 1, "MEDIUM": 2, "LOW": 3}

# Step 2: Sort tasks by priority
tasks.sort(key=lambda task: priority_order[task["priority"]])

# Step 3: Display tasks
print("Here are your tasks organized by priority:\n")


def display_tasks():
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']}  —  Priority: {task['priority']}")
    print("\n")


display_tasks()

# Step 4: Allow user to mark tasks as done
while tasks:
    user_input = input("Which task have you completed? Enter the task number or type 'none': ").strip().lower()

    if user_input == "none":
        print("Okay! Come back when you've finished more tasks.")
        break

    if user_input.isdigit():
        task_number = int(user_input)

        if 1 <= task_number <= len(tasks):
            completed_task = tasks.pop(task_number - 1)
            print(f"Nice job! You completed: {completed_task['name']}\n")

            if tasks:
                print("Remaining tasks:")
                display_tasks()
            else:
                print("All tasks completed! Great job staying organized!")
                break
        else:
            print("Invalid task number. Try again.\n")
    else:
        print("Invalid input. Try again.\n")
