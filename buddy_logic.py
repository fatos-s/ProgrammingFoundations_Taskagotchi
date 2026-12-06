
from user_input import SIZE_INFO, ask_number
from task import show_tasks
import random
from datetime import datetime, timedelta

CAFFEINE_LOSS_PER_HOUR = 5


def decay_caffeine(buddy):
    last = datetime.fromisoformat(buddy["last_seen"])
    hours = (datetime.now() - last) // timedelta(hours=1)
    if hours >= 1:
        old = buddy["caffeine"]
        buddy["caffeine"] = max(0, old - hours * CAFFEINE_LOSS_PER_HOUR)
        lost = old - buddy["caffeine"]
        print(f"While you were away, {buddy['name']} lost {lost}% caffeine.")
    buddy["last_seen"] = datetime.now().isoformat()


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

    say_reaction(buddy, size)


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
    "hyper": "| ☆ ▽ ☆ |_)",
    "happy": "| ^ o ^ |_)",
    "sleepy": "| - . - |_)",
    "sad": "| . _ . |_)"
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

# US-08: Buddy evolution


STAGES = [
    (1, "Espresso Sprout"),
    (3, "Cappuccino Cadet"),
    (5, "Latte Legend"),
    (8, "Grand Barista")
]


def get_stage(level):
    """Return the stage name for the given level"""
    stage = "Espresso Sprout"
    for start, name in STAGES:
        if start <= level:
            stage = name
    return stage


def show_buddy(buddy):
    """US-05: Display the coffee buddy and its mood."""

    caffeine = buddy["caffeine"]
    xp = buddy["experience_points"]
    xp_needed = buddy["level"] * 50

    mood = get_mood(caffeine)
    face = FACES[mood]
    stage = get_stage(buddy["level"])

    print("_______")
    print(face)
    print("\\______/")

    print(
        f"{buddy['name']} - Lv {buddy['level']} {stage} "
        f"(mood: {mood})"
    )

    print(f"Caffeine [{create_bar(caffeine, 100)}] {caffeine}%")
    print(f"XP       [{create_bar(xp, xp_needed)}] {xp}/{xp_needed}")


def create_bar(value, maximum):
    """Create a progress bar with 20 characters."""

    filled = int(value / maximum * 20)
    empty = 20 - filled

    return "#" * filled + "-" * empty


REACTIONS = {
    "S": [
        "Thanks a latte!",
        "Small task, big vibes!",
        "Espresso yourself!"
    ],
    "M": [
        "A latte love for you!",
        "Now we're brewing!",
        "You're my favorite human!"
    ],
    "L": [
        "WHOA. Frappe-sized win!",
        "UNLIMITED COFFEE POWER!",
        "I'm vibrating with happiness!"
    ],
    "hyper": [
        "I CAN SEE THROUGH TIME!",
        "More tasks! MORE COFFEE!"
    ],
    "happy": [
        "Life is brew-tiful!",
        "Everything is better with coffee."
    ],
    "sleepy": [
        "zzz... feed me tasks...",
        "Running on decaf vibes here..."
    ],
    "sad": [
        "Where did all the coffee go?",
        "I'm feeling depresso..."
    ],
    "pet": [
        "That was brew-tiful!",
        "You're the best!",
        "Aww, I feel warm and fuzzy!"
    ]
}


def say_reaction(buddy, category):
    """US-06: Display a random buddy reaction."""

    reaction = random.choice(REACTIONS[category])
    print(f'{buddy["name"]} says: "{reaction}"')


def greet_buddy(buddy):
    """US-06: Greet the user based on the current mood."""

    mood = get_mood(buddy["caffeine"])
    say_reaction(buddy, mood)


def pet_buddy(buddy):
    """US-06: Pet the buddy and display a happy reaction."""

    print("      )  (")
    print("     _______")
    print("    | ^_^ |__)")
    print("    |_______|")

    say_reaction(buddy, "pet")


def add_experience(buddy_dict, xp_to_add):
    """
    US-07 / US 08: Earn XP and level up (while saving extra XP for the
    next level) and add an evolution message when the stage changes.

    Calculates required XP as level * 50 and uses a while loop to
    support multiple consecutive level-ups while carrying over
    remaining XP.

    Parameters:
        buddy_dict (dict): The buddy sub-dictionary containing 'level',
                           'experience_points', and optionally 'name'.
        xp_to_add (int): Amount of XP gained from completing a task.

    Returns:
        list[str]: Celebration messages for each level gained,
        plus an evolution message if the stage changed.
    """
    messages = []
    buddy_dict["experience_points"] += xp_to_add
    buddy_name = buddy_dict.get("name", "Bean")
    old_stage = get_stage(buddy_dict["level"])
    # Keep leveling up as long as there is enough XP
    while True:
        xp_needed = buddy_dict["level"] * 50
        if buddy_dict["experience_points"] >= xp_needed:
            buddy_dict["experience_points"] -= xp_needed
            buddy_dict["level"] += 1
            new_level = buddy_dict["level"]
            messages.append(
                f"Yes! LEVEL UP! {buddy_name} is now level {new_level}!"
            )
        else:
            break
    new_stage = get_stage(buddy_dict["level"])
    if old_stage != new_stage:
        messages.append(
            f"*** {buddy_name} evolved into a {new_stage}! ***"
        )

    return messages


if __name__ == "__main__":
    print('test')
