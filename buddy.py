
from user_input import SIZE_INFO, ask_number
from progress import add_experience
from task import show_tasks


def feed_buddy(buddy, size):
    """US-04: Feed the buddy after completing a task."""

    reward = SIZE_INFO[size]

    buddy["caffeine"] = min(
        100, buddy["caffeine"] + reward["caffeine"]
    )

    messages = add_experience(buddy, reward["xp"])

    print(
        f"You fed {buddy['name']} a {reward['name']}! "
        f"+{reward['xp']} XP, "
        f"+{reward['caffeine']}% caffeine"
    )

    for message in messages:
        print(message)


def finish_task(tasks, buddy):
    """US-04: Complete an open task and feed the buddy."""

    open_tasks = [
        task for task in tasks
        if not task["done"]
    ]

    if not open_tasks:
        print("No open tasks to finish.")
        return

    show_tasks(tasks)

    number = ask_number(
        "Choose task (0 to cancel): ",
        0,
        len(open_tasks)
    )

    if number == 0:
        return

    task = open_tasks[number - 1]
    task["done"] = True

    feed_buddy(buddy, task["size"])
