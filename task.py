from user_input import SIZE_INFO


def add_task(tasks):
    """US-01: Add a new task."""

    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    while True:
        size = input("Choose size (S/M/L): ").strip().upper()

        if size in SIZE_INFO:
            break

        print("Invalid size. Please choose S, M or L.")

    task = {
        "title": title,
        "size": size,
        "done": False
    }

    tasks.append(task)
    print(f"Added '{title}'!")


def show_tasks(tasks):
    """US-02: Display all open tasks."""

    open_tasks = [
        task for task in tasks
        if not task["done"]
    ]

    if not open_tasks:
        print("No open tasks. Your buddy is bored!")
        return

    print("\n--- Your Open Tasks ---")

    for number, task in enumerate(open_tasks, start=1):
        size_info = SIZE_INFO[task["size"]]

        print(
            f"{number}. {task['title']} - "
            f"{size_info['name']} ({task['size']}), +{size_info['xp']} XP"
        )


def delete_task(tasks):
    """US-03: Delete an open task."""

    open_tasks = [
        task for task in tasks
        if not task["done"]
    ]

    if not open_tasks:
        print("No open tasks to delete.")
        return

    show_tasks(tasks)

    while True:
        try:
            number = int(
                input("Enter task number to delete (0 to cancel): ")
            )

            if number == 0:
                print("Deletion cancelled.")
                return

            if 1 <= number <= len(open_tasks):
                task_to_delete = open_tasks[number - 1]
                tasks.remove(task_to_delete)
                print("Poof! Gone.")
                return

            print(
                f"Please choose between 1 and "
                f"{len(open_tasks)} (0 to cancel)."
            )

        except ValueError:
            print("Please enter a valid number.")


def edit_task(tasks):
    """US-10: Edit the name or the size of open tasks"""

    open_tasks = [
        task for task in tasks
        if not task["done"]
    ]
    if not open_tasks:
        print("No open tasks to edit.")
        return

    show_tasks(tasks)

    while True:
        try:
            number = int(
                input("\nEnter task number to edit (0 to cancel): ")
            )

            if number == 0:
                print("Edit cancelled.")
                return

            if 1 <= number <= len(open_tasks):
                task_to_edit = open_tasks[number - 1]
                new_title = input(
                    "Enter new task title (Enter to keep): "
                ).strip()

                old_title = task_to_edit["title"]
                old_xp_size = task_to_edit["size"]

                if new_title:
                    task_to_edit["title"] = new_title

                while True:
                    new_xp_size = input(
                        "Enter new task size (S/M/L, Enter to keep): "
                    ).strip().upper()

                    if not new_xp_size:
                        break

                    if new_xp_size in SIZE_INFO:
                        task_to_edit["size"] = new_xp_size
                        break

                    print("Invalid size. Please choose S, M or L.")

                if old_title != task_to_edit["title"]:
                    print(
                        f"Updated title: '{old_title}' -> "
                        f"'{task_to_edit['title']}'"
                    )

                if old_xp_size != task_to_edit["size"]:
                    old_size_name = SIZE_INFO[old_xp_size]["name"]
                    current_size = task_to_edit["size"]
                    new_size_name = SIZE_INFO[current_size]["name"]
                    print(
                        f"Updated size: '{old_size_name} ({old_xp_size})' "
                        f"-> '{new_size_name} ({current_size})'"
                    )

                if (old_title == task_to_edit["title"]
                        and old_xp_size == task_to_edit["size"]):
                    print("\nSame task, same taste. Nothing changed.")
                return

            print(
                f"Please choose between 1 and "
                f"{len(open_tasks)} (0 to cancel)."
            )

        except ValueError:
            print("Please enter a valid number.")


def filter_tasks_by_size(tasks):
    """US-11: Filter open tasks by size."""

    while True:
        size = input("Enter task size you want to filter: ").strip().upper()

        if size in SIZE_INFO:
            break
        print("Invalid size. Please choose S, M or L.")

    matching_tasks = [
        task for task in tasks
        if not task["done"] and task["size"] == size
    ]

    if not matching_tasks:
        print(f"No open {SIZE_INFO[size]['name']} ({size}) tasks found.")
    else:
        for number, task in enumerate(matching_tasks, start=1):
            size_info = SIZE_INFO[task["size"]]
            print(
                f"{number}. {task['title']} - "
                f"{size_info['name']} ({task['size']}), +{size_info['xp']} XP"
            )


def count_open_tasks(tasks):
    """Returns how many tasks are still open"""
    return len([task for task in tasks if not task["done"]])


def count_completed_tasks(tasks):
    """Returns how many tasks are already completed"""
    return len([task for task in tasks if task["done"]])


def show_completed_tasks(tasks):
    """US-12 shows all completed tasks for option 9 and shows the total XP"""

    matching_tasks = [task for task in tasks if task["done"]]

    print("\n--- Your Completed Tasks ---")

    if not matching_tasks:
        print("No completed tasks yet. Time to get some coffee!")

    else:
        for task in matching_tasks:
            size_info = SIZE_INFO[task["size"]]
            print(
                f"[x] {task['title']} - "
                f"{size_info['name']} ({task['size']}), +{size_info['xp']} XP"
            )

        if (len(matching_tasks) == 1):
            word = "task"
        else:
            word = "tasks"

        total_completed_xp = sum(
            [SIZE_INFO[task["size"]]["xp"] for task in matching_tasks]
        )

        print(
            f"\nTotal completed: {len(matching_tasks)} {word} "
            f"({total_completed_xp} XP earned)"
        )
