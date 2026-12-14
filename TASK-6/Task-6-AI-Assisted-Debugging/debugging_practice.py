"""
debugging_practice.py
---------------------
Original buggy Python examples for Task 6: Debug with AI Properly.

This file intentionally preserves the three original buggy functions so they
can be documented, inspected, and tested individually without hiding the bugs.

Usage:
    python debugging_practice.py 1   # Run Bug 1 (ZeroDivisionError)
    python debugging_practice.py 2   # Run Bug 2 (Logical Error)
    python debugging_practice.py 3   # Run Bug 3 (TypeError)
    python debugging_practice.py     # Demonstrate all 3 bugs safely one by one
"""

import sys
import traceback


# ==============================================================================
# BUG 1: ZeroDivisionError
# Expected behaviour:
#   Calculate the average of numbers and raise a meaningful ValueError for an
#   empty list.
# ==============================================================================
def calculate_average(numbers):
    return sum(numbers) / len(numbers)


# ==============================================================================
# BUG 2: Logical Error
# Expected behaviour:
#   Correctly identify even numbers (True) and odd numbers (False).
# ==============================================================================
def is_even(number):
    return number % 2 == 1


# ==============================================================================
# BUG 3: TypeError
# Expected behaviour:
#   Count the number of vowels (a, e, i, o, u) correctly in a given string.
# ==============================================================================
def count_vowels(text):
    count = 0

    for char in text.lower:
        if char in "aeiou":
            count += 1

    return count


def run_bug_1():
    """Execute Bug 1 directly (raises ZeroDivisionError)."""
    print("Running Bug 1: calculate_average([])")
    print(calculate_average([]))


def run_bug_2():
    """Execute Bug 2 directly (prints incorrect boolean result)."""
    print("Running Bug 2: is_even(4)")
    print(is_even(4))


def run_bug_3():
    """Execute Bug 3 directly (raises TypeError)."""
    print('Running Bug 3: count_vowels("Dharani")')
    print(count_vowels("Dharani"))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        choice = sys.argv[1]
        if choice == "1":
            run_bug_1()
        elif choice == "2":
            run_bug_2()
        elif choice == "3":
            run_bug_3()
        else:
            print("Invalid argument. Use 1, 2, or 3.")
    else:
        # Run each buggy example inside its own try/except block so that an
        # exception in Bug 1 does not prevent Bug 2 and Bug 3 from running.
        for label, runner in [
            ("BUG 1 (ZeroDivisionError)", run_bug_1),
            ("BUG 2 (Logical Error)", run_bug_2),
            ("BUG 3 (TypeError)", run_bug_3),
        ]:
            print(f"--- {label} ---")
            try:
                runner()
            except Exception:
                traceback.print_exc(file=sys.stdout)
            print()
