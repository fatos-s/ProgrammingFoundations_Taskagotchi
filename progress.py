"""
progress.py - Progression, leveling, and buddy evolution module.

Assigned User Stories:
  - US-07: Earn XP and level up (while saving extra XP for the next level)
  - US-08: Watch my buddy evolve through dynamic stage thresholds
  - US-09: Caffeine decays over time based on elapsed minutes

Provides calculations and state transformations for level-ups,
evolution stages, and time-based caffeine decay calculations.

"""


def add_experience(buddy_dict, xp_to_add):
    """
    US-07: Earn XP and level up (while saving extra XP for the next level)
    
    Calculates required XP as level * 50 and uses a while loop to
    support multiple consecutive level-ups while carrying over
    remaining XP.

    Parameters:
        buddy_dict (dict): The buddy sub-dictionary containing 'level',
                           'experience_points', and optionally 'name'.
        xp_to_add (int): Amount of XP gained from completing a task.

    Returns:
        list[str]: Celebration messages for each level gained.
    """
    messages = []
    buddy_dict["experience_points"] += xp_to_add
    buddy_name = buddy_dict.get("name", "Bean")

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

    return messages


if __name__ == "__main__":
  print("testing add_experience()")
    