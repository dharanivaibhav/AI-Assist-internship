"""Unit tests for the calculate_average function in calculator.py."""

import pytest

from calculator import calculate_average


# =====================================================================
# Part 1: Core / AI-Generated Unit Tests
# =====================================================================


def test_normal_positive_numbers():
    """Test average calculation with a standard list of positive integers."""
    assert calculate_average([10, 20, 30]) == 20.0


def test_single_element_list():
    """Test average calculation when the list contains only one number."""
    assert calculate_average([42]) == 42.0


def test_zero_values():
    """Test average calculation when all elements in the list are zero."""
    assert calculate_average([0, 0, 0]) == 0.0


def test_negative_numbers():
    """Test average calculation with a list of negative numbers."""
    assert calculate_average([-10, -20, -30]) == -20.0


def test_decimal_numbers():
    """Test average calculation with floating-point (decimal) numbers."""
    assert calculate_average([1.5, 2.5, 3.5]) == pytest.approx(2.5)


def test_empty_list_raises_value_error():
    """Test that passing an empty list raises a ValueError."""
    with pytest.raises(ValueError, match="empty list"):
        calculate_average([])


def test_large_numbers():
    """Test average calculation with very large integer values."""
    numbers = [1_000_000_000, 2_000_000_000, 3_000_000_000]
    assert calculate_average(numbers) == 2_000_000_000.0


def test_mixed_positive_and_negative_numbers():
    """Test average calculation with both positive and negative numbers."""
    assert calculate_average([-10, 0, 10, 20]) == 5.0


# =====================================================================
# Part 2: Additional Edge Cases (Added After Reviewing Initial Tests)
# =====================================================================


def test_floating_point_precision():
    """Verify IEEE-754 floating-point precision is handled safely via approx."""
    # 0.1 + 0.2 + 0.3 in Python equals 0.6000000000000001, not exactly 0.6.
    assert calculate_average([0.1, 0.2, 0.3]) == pytest.approx(0.2)


def test_cancelling_positive_and_negative_values():
    """Verify symmetric opposite numbers cancel out to exactly 0.0."""
    assert calculate_average([-25, 25]) == 0.0


def test_non_terminating_decimal_average():
    """Verify averages that produce repeating decimals (e.g., 5 / 3)."""
    assert calculate_average([1, 2, 2]) == pytest.approx(1.6666666667)


def test_mixed_integers_and_floats():
    """Verify lists combining integers and decimals calculate accurately."""
    assert calculate_average([1, 2.5, 3, 4.5]) == pytest.approx(2.75)


def test_negative_decimal_numbers():
    """Verify negative floating-point numbers produce the expected negative mean."""
    assert calculate_average([-1.5, -2.5, -3.5]) == pytest.approx(-2.5)


def test_single_zero_and_single_negative_element():
    """Verify single-element edge cases for 0 and a negative number."""
    assert calculate_average([0]) == 0.0
    assert calculate_average([-7.5]) == pytest.approx(-7.5)


def test_identical_duplicate_values():
    """Verify a list of identical repeated values returns that same value."""
    assert calculate_average([7, 7, 7, 7]) == 7.0
