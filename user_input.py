"""
user_input.py - Centralized user input collection and validation.
"""

SIZE_INFO = {
    "S": {"name": "Espresso", "xp": 10, "caffeine": 10},
    "M": {"name": "Latte", "xp": 25, "caffeine": 20},
    "L": {"name": "Frappe", "xp": 50, "caffeine": 35},
}


def ask_number(prompt, min_val, max_val):
    """
    Ask the user for an integer within an inclusive range [min_val, max_val].
    Repeats until the user enters a number between min_val and max_val.
    """
    
    while True:
        user_input = input(prompt).strip()
        try:
            number = int(user_input)
            if min_val <= number <= max_val:
                return number
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")

def ask_yes_no(prompt):
    """
    Ask the user a yes/no question.
    Repeats until the user enters 'y' or 'n' and returns the answer.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer == "y" or answer == "n":
            return answer
        else:
            print('Please type "y" or "n".')
      

