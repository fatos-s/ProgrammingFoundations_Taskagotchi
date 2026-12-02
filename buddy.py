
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



# US-05: Buddy mood and appearance

FACES = {
    "hyper": ">w<",
    "happy": "^_^",
    "sleepy": "-_-",
    "sad": ";_;"
}


def get_mood(caffeine):
    """Determine the buddy's mood based on caffeine."""

    if caffeine >= 90:
        return "hyper"
    elif caffeine >= 50:
        return "happy"
    elif caffeine >= 20:
        return "sleepy"
    else:
        return "sad"



def show_buddy(buddy):
    """US-05: Display the coffee buddy and its mood."""

    caffeine = buddy["caffeine"]
    xp = buddy["experience_points"]
    xp_needed = buddy["level"] * 50

    mood = get_mood(caffeine)
    face = FACES[mood]

    print("      )  (")
    print("     _______")
    print(f"    | {face} |__)")
    print("    |_______|")

    print(
        f"{buddy['name']} - Lv {buddy['level']} "
        f"(mood: {mood})"
    )

    print(f"Caffeine [{create_bar(caffeine, 100)}] {caffeine}%")
    print(f"XP       [{create_bar(xp, xp_needed)}] {xp}/{xp_needed}")


def create_bar(value, maximum):
    """Create a progress bar with 20 characters."""

    filled = int(value / maximum * 20)
    empty = 20 - filled

    return "#" * filled + "-" * empty