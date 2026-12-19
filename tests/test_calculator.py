"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for subtraction, including operand order and signed numbers."""

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            pytest.param(9, 4, 5, id="positive-operands"),
            pytest.param(4, 9, -5, id="negative-result"),
            pytest.param(-8, -3, -5, id="negative-operands"),
            pytest.param(8, -3, 11, id="subtract-negative"),
            pytest.param(7, 7, 0, id="equal-operands"),
            pytest.param(7, 0, 7, id="subtract-zero"),
            pytest.param(5.5, 1.25, 4.25, id="fractional-operands"),
        ],
    )
    def test_subtract(self, a, b, expected):
        calc = Calculator()

        result = calc.subtract(a, b)

        assert result == pytest.approx(expected)


class TestMultiplication:
    """Tests for multiplication of signed, zero, and fractional operands."""

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            pytest.param(6, 4, 24, id="positive-operands"),
            pytest.param(-6, 4, -24, id="one-negative"),
            pytest.param(-6, -4, 24, id="two-negatives"),
            pytest.param(0, 4, 0, id="zero-first"),
            pytest.param(6, 0, 0, id="zero-second"),
            pytest.param(7, 1, 7, id="multiply-by-one"),
            pytest.param(2.5, 1.5, 3.75, id="fractional-operands"),
        ],
    )
    def test_multiply(self, a, b, expected):
        calc = Calculator()

        result = calc.multiply(a, b)

        assert result == pytest.approx(expected)


class TestDivision:
    """Tests for division with valid denominators and the zero guard."""

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            pytest.param(12, 4, 3, id="positive-operands"),
            pytest.param(7, 2, 3.5, id="non-integer-quotient"),
            pytest.param(-12, 4, -3, id="negative-numerator"),
            pytest.param(12, -4, -3, id="negative-denominator"),
            pytest.param(-12, -4, 3, id="two-negatives"),
            pytest.param(0, 4, 0, id="zero-numerator"),
            pytest.param(7, 1, 7, id="divide-by-one"),
            pytest.param(2.5, 0.5, 5, id="fractional-operands"),
        ],
    )
    def test_divide(self, a, b, expected):
        calc = Calculator()

        result = calc.divide(a, b)

        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("denominator", [0, 0.0, -0.0])
    def test_divide_by_zero_raises_value_error(self, denominator):
        calc = Calculator()

        with pytest.raises(ValueError, match=r"^Cannot divide by zero$"):
            calc.divide(7, denominator)


class TestInputRange:
    """Check both operands at and beyond the specified input limits."""

    @pytest.mark.parametrize("operation", ["add", "subtract", "multiply", "divide"])
    @pytest.mark.parametrize(
        ("a", "b"),
        [(1_000_001, 1), (-1_000_001, 1), (1, 1_000_001), (1, -1_000_001)],
    )
    def test_out_of_range_inputs(self, operation, a, b):
        calc = Calculator()

        with pytest.raises(InvalidInputException) as exc_info:
            getattr(calc, operation)(a, b)

        invalid_value = a if abs(a) > 1_000_000 else b
        assert str(exc_info.value) == f"Input out of range: {invalid_value}"

    @pytest.mark.parametrize(
        ("operation", "a", "b", "expected"),
        [
            ("add", 1_000_000, 1, 1_000_001),
            ("add", -1_000_000, 1, -999_999),
            ("add", 1, 1_000_000, 1_000_001),
            ("add", 1, -1_000_000, -999_999),
            ("subtract", 1_000_000, 1, 999_999),
            ("subtract", -1_000_000, 1, -1_000_001),
            ("subtract", 1, 1_000_000, -999_999),
            ("subtract", 1, -1_000_000, 1_000_001),
            ("multiply", 1_000_000, 2, 2_000_000),
            ("multiply", -1_000_000, 2, -2_000_000),
            ("multiply", 2, 1_000_000, 2_000_000),
            ("multiply", 2, -1_000_000, -2_000_000),
            ("divide", 1_000_000, 2, 500_000),
            ("divide", -1_000_000, 2, -500_000),
            ("divide", 2, 1_000_000, 0.000002),
            ("divide", 2, -1_000_000, -0.000002),
        ],
    )
    def test_valid_boundary_inputs(self, operation, a, b, expected):
        calc = Calculator()

        result = getattr(calc, operation)(a, b)

        assert result == pytest.approx(expected)
