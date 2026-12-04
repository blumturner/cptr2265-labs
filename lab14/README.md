# Lab 14 Starter: Legacy Parking Billing System (Python)

Requires **Python 3.10+**. Unzip this into the root of your `cptr2265-labs` repository so the files land in `lab14/`.

MCTC Parking Services has been billing parking permits with this program since 2019. It produces correct bills, but nobody wants to change it. Your job in Part A is to find out why, and then fix it without changing what it does.

## What's inside
| Path | What it is |
|---|---|
| `legacy/parking.py` | Permit data, billing logic, and reports |
| `legacy/utils.py` | Formatting and tax helpers |
| `legacy/main.py` | Runs the billing for the sample data |
| `legacy/data/permits.csv` | Sample permit data |
| `expected_output.txt` | Exactly what the program prints today |

## Run it
```
cd lab14/legacy
python main.py
```

## Your refactoring must not change behavior
Refactoring changes the structure of code, not what it does. After each refactoring step, run the program and compare its output to `expected_output.txt`:
```
python main.py > ../my_output.txt
git diff --no-index expected_output.txt my_output.txt    # no output means identical
```
Even better, write a few characterization tests first that lock in today's behavior, then refactor under their protection.

## Suggested workflow (Part A)
1. **Commit the original** exactly as given.
2. **Annotate:** add a comment such as `CODE SMELL (Long Method): ...` at each smell you find, and document at least 6 distinct smells in `lab14/smells.md` (name, location, why it is a problem, which refactoring fixes it). Commit.
3. **Refactor** using at least 4 different refactoring techniques (for example Extract Method, Replace Magic Number with Symbolic Constant, Introduce Parameter Object, Replace Conditional with Polymorphism, Remove Dead Code, Rename Variable, Move Method). Commit after each technique, with a message naming it, so your history shows the progression.
