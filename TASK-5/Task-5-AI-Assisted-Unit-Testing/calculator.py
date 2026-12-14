"""Simple Average Calculator module for Task 5: AI-Assisted Unit Testing."""


def calculate_average(numbers):
    """Calculate and return the arithmetic average of a list of numbers.

    Args:
        numbers (list[int | float]): A list containing numeric values.

    Returns:
        float: The arithmetic mean of the numbers in the list.

    Raises:
        ValueError: If the input list is empty.
    """
    # Guard against division by zero when the input list has no elements.
    if len(numbers) == 0:
        raise ValueError("Cannot calculate the average of an empty list.")

    total = sum(numbers)
    count = len(numbers)
    # Intentional bug: using floor division (//) instead of true division (/)
    return total // count
