"""
main.py - Entry point and console controller for Taskagotchi.

Coordinates the application lifecycle, turn-based elapsed time calculations,
interactive menu navigation, and module dispatching.
"""

import sys
import task
from buddy_logic import (
    finish_task, show_buddy, greet_buddy, pet_buddy, decay_caffeine
)
from storage import load_game_data, save_game_data, reset_game_data
from user_input import ask_number, ask_yes_no

MENU_WIDTH = 78


def print_menu(data):
    """Display the official Taskagotchi interactive console menu."""
    print("\n" + "=" * MENU_WIDTH)
    print("   TASKAGOTCHI".center(MENU_WIDTH))
    print("      ⛾".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    open_count = task.count_open_tasks(data["tasks"])
    done_count = task.count_completed_tasks(data["tasks"])
    print(f"Open tasks: {open_count} | Completed: {done_count}"
          .center(MENU_WIDTH))
    print("-" * MENU_WIDTH)
    print(f"  {'1) Show tasks':<26} {'2) Add task':<26} "
          f"{'3) Finish task (feed!)':<26}")
    print(f"  {'4) Delete task':<26} {'5) Check on buddy':<26} "
          f"{'6) Pet buddy':<26}")
    print(f"  {'7) Edit task':<26} {'8) Filter tasks by size':<26} "
          f"{'9) Completed tasks':<26}")
    print(f"  {'0) Save & quit:':<25} {'10) Reset game'}")
    print("=" * MENU_WIDTH)


def run_onboarding(data):
    """Ask for the buddy's name on a new game and return the buddy."""
    buddy = data.setdefault("taskagotchi", {})
    if "name" not in buddy:
        print("\n--- Welcome to Taskagotchi! ---")
        prompt = "Name your coffee buddy (press Enter for 'Bean'): "
        chosen_name = input(prompt).strip()
        buddy["name"] = chosen_name or "Bean"
        save_game_data(data)
        print(f"Awesome! Your buddy is named {buddy['name']}!\n")
    return buddy


def main():
    """Main application loop managing game state and user navigation."""

    print("\n" + "=" * MENU_WIDTH)
    print("\nStarting Taskagotchi...")
    data = load_game_data()
    buddy = run_onboarding(data)
    decay_caffeine(buddy)

    # Using .get() to avoid a KeyError when a dictionary key is missing
    username = data.get("username", "Team D")
    buddy_name = buddy.get("name", "Bean")
    print(f"Welcome back, {username}! "
          f"Your buddy {buddy_name} is waiting for you.")
    show_buddy(buddy)
    greet_buddy(buddy)

    while True:
        print_menu(data)
        choice = ask_number("  Select an option (0-10): ", 0, 10)

        if choice == 0:
            print("\nSaving your progress...")
            save_game_data(data)
            print("Goodbye! See you next coffee break.")
            print("_______zzZ")
            print("| — o — |_)")
            print("\\______/")
            sys.exit(0)

        elif choice == 1:
            print("\n[Option 1] Show tasks selected "
                  "(connecting to task.py)...")
            task.show_tasks(data["tasks"])
            input("\nPress Enter to return to the menu...")
        elif choice == 2:
            print("\n[Option 2] Add task selected (connecting to task.py)...")
            task.add_task(data["tasks"])
        elif choice == 3:
            print("\n[Option 3] Finish task selected...")
            finish_task(data["tasks"], buddy)
        elif choice == 4:
            print("\n[Option 4] Delete task selected...")
            task.delete_task(data["tasks"])
        elif choice == 5:
            print("\n--- Your Coffee Buddy ---")
            show_buddy(buddy)
            input("\nPress Enter to return to the menu...")
        elif choice == 6:
            pet_buddy(buddy)
            input("\nPress Enter to return to the menu...")
        elif choice == 7:
            print("\n[Option 7] Edit task selected...")
            task.edit_task(data["tasks"])
        elif choice == 8:
            print("\n[Option 8] Filter tasks selected...")
            task.filter_tasks_by_size(data["tasks"])
        elif choice == 9:
            print("\n[Option 9] Completed tasks selected...")
            task.show_completed_tasks(data["tasks"])
            input("\nPress Enter to return to the menu...")
        elif choice == 10:
            if ask_yes_no("Reset all data? (y/n): ") == "y":
                data = reset_game_data()
                buddy = run_onboarding(data)
                show_buddy(buddy)
                greet_buddy(buddy)
        save_game_data(data)


if __name__ == "__main__":
    main()
