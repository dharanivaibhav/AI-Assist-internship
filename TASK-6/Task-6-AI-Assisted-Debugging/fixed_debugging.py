"""
fixed_debugging.py
------------------
Corrected versions of the three buggy Python functions for Task 6:
Debug with AI Properly, along with an automated verification suite covering
all required test cases.
"""


# ==============================================================================
# FIX 1: Average Calculator (Handling Empty Lists)
# ==============================================================================
def calculate_average(numbers):
    """
    Calculate the arithmetic average of a list of numbers.

    Raises:
        ValueError: If the input list is empty.
    """
    # Guard against division by zero when the input list has no elements.
    if len(numbers) == 0:
        raise ValueError("Cannot calculate the average of an empty list.")

    return sum(numbers) / len(numbers)


# ==============================================================================
# FIX 2: Even Number Checker (Fixing Modulo Comparison)
# ==============================================================================
def is_even(number):
    """
    Return True if `number` is even, or False if `number` is odd.
    """
    # An integer is even when its remainder after dividing by 2 is 0 (not 1).
    return number % 2 == 0


# ==============================================================================
# FIX 3: Vowel Counter (Calling the .lower() Method)
# ==============================================================================
def count_vowels(text):
    """
    Count the number of vowels (a, e, i, o, u) in the given string.
    """
    count = 0

    # Call text.lower() with parentheses so we iterate over the lowercase string,
    # rather than referencing the uncalled str.lower method object.
    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count


def verify_all_fixes():
    """Run and verify all required test cases for Bugs 1, 2, and 3."""
    all_passed = True

    print("=" * 65)
    print("VERIFYING BUG 1 FIX: calculate_average(numbers)")
    print("=" * 65)
    bug1_cases = [
        ("Normal numbers", [10, 20, 30], 20.0),
        ("Single number", [5], 5.0),
        ("Negative numbers", [-5, 5], 0.0),
    ]
    for label, test_input, expected in bug1_cases:
        actual = calculate_average(test_input)
        passed = actual == expected
        all_passed = all_passed and passed
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {label}: input={test_input} | expected={expected} | actual={actual}")

    # Verify empty list raises ValueError
    try:
        actual = calculate_average([])
        all_passed = False
        print(f"[FAIL] Empty list: input=[] | expected=ValueError | actual={actual}")
    except ValueError as exc:
        print(
            f"[PASS] Empty list: input=[] | expected=ValueError | actual={exc!r}"
        )

    print()
    print("=" * 65)
    print("VERIFYING BUG 2 FIX: is_even(number)")
    print("=" * 65)
    bug2_cases = [
        ("Positive even number", 4, True),
        ("Odd number", 5, False),
        ("Negative even number", -4, True),
        ("Zero", 0, True),
    ]
    for label, test_input, expected in bug2_cases:
        actual = is_even(test_input)
        passed = actual is expected
        all_passed = all_passed and passed
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {label}: input={test_input} | expected={expected} | actual={actual}")

    print()
    print("=" * 65)
    print("VERIFYING BUG 3 FIX: count_vowels(text)")
    print("=" * 65)
    bug3_cases = [
        ("Mixed-case name", "Dharani", 3),
        ("Uppercase word", "HELLO", 2),
        ("Word with one vowel", "Python", 1),
        ("Empty string", "", 0),
    ]
    for label, test_input, expected in bug3_cases:
        actual = count_vowels(test_input)
        passed = actual == expected
        all_passed = all_passed and passed
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {label}: input={test_input!r} | expected={expected} | actual={actual}")

    print()
    print("=" * 65)
    if all_passed:
        print("ALL 12 VERIFICATION TESTS PASSED!")
    else:
        print("SOME VERIFICATION TESTS FAILED!")
        raise SystemExit(1)
    print("=" * 65)


if __name__ == "__main__":
    verify_all_fixes()
