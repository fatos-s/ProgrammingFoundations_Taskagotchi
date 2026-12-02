# Questions for coaching – Taskagotchi 

## 1. Same name for a module and a variable

In `main.py` there is a module `buddy` (`buddy.py`) and a variable `buddy`. The variable overwrites the module:

```python
import buddy
def main():
    buddy = data["taskagochi"]
    buddy.finish_task(...)   # AttributeError: 'dict' object has no attribute 'finish_task'
```

**Line:** `main.py:10` (`import buddy`), `main.py:37` (`buddy = data.setdefault(...)`), `main.py:69` (`buddy.finish_task(data)`).

**Question:** What is the best way to solve this? `from buddy import finish_task`, `import buddy as buddy_module`, or renaming the variable?


## Solution: 
Rename the module to logic

---

## 2. Confusing names: `task` and `tasks`

In our code, `task` means several things: the module `task.py`, a single task in loops, and a dictionary in `add_task`. For example:

```python
open_tasks = [task for task in tasks if not task["done"]]
```

This is not an error, but it is hard to read for beginners.

**Line:** `main.py:9` (`import task`), `task.py:26` (dictionary named `task` in `add_task`), and the loops `for task in tasks` in `task.py:40`, `63`, `107`, `119` and `124`.

**Question:** Which names do you recommend for the module, the list and a single element?

## Solution
its okay, we can keep it this way

---

## 3. Where does logic belong?

The status line in the menu (buddy data, number of open tasks) is written in `main.py`, but thematically it belongs to `buddy.py` and `task.py`.

**Line:** `main.py:21-22` (status line in `print_menu`), `task.py:117` (`count_open_tasks`).

**Question:** Should `main.py` only coordinate, and should functions return values (`return`) instead of printing?

## Solution
decide what we want to do with it and where it should belong

---

## 4. Menu: `if/elif` or dictionary?

Our menu has ten cases (one `if` and nine `elif`), and the functions need different arguments.

**Line:** `main.py:55-85`.

**Question:** Is `if/elif` enough for a project of this size or should we try for a more compact solution?

## Solution
not really a repitition, there are other options but we didnt have them yet so just leave it

---

## 5. Teamwork

Everyone changes `main.py`, and we work directly on `main` without branches.

**Line:** `main.py:9-10` (imports) and `main.py:61-85` (one block per menu option, each owned by a different person).

**Questions:** How do we avoid conflicts? Do you expect branches? Are "WIP" commits acceptable?

---

## 6. Smaller points

- `SIZE_INFO` exists twice (`task.py:2` without caffeine, `user_input.py:5` with caffeine). Where should it live?
- The key `"taskagochi"` is misspelled but is already stored in `save.json` (`storage.py:28`, `main.py:37`). Should we fix it or leave it?

##
size info should go to user input call sizeinfo in task by importing, line 18 -24 should be an own function in user input. 
