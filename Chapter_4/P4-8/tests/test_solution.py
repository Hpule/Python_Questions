import pytest
import sys
import os
import importlib.util

# Import module with hyphen in name
spec = importlib.util.spec_from_file_location("mod_4_8", os.path.join(os.path.dirname(__file__), "../4-8.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
reverse_digits = mod.reverse_digits


class TestReverseDigits:
    """20 comprehensive test cases for reverse_digits function."""
    
    def test_positive_example_42(self):
        """Test 42 -> 24."""
        assert reverse_digits(42) == 24
    
    def test_negative_example_314(self):
        """Test -314 -> -413."""
        assert reverse_digits(-314) == -413
    
    def test_single_digit_positive(self):
        """Single positive digit remains unchanged."""
        assert reverse_digits(5) == 5
    
    def test_single_digit_negative(self):
        """Single negative digit remains unchanged."""
        assert reverse_digits(-5) == -5
    
    def test_zero(self):
        """Zero reverses to zero."""
        assert reverse_digits(0) == 0
    
    def test_trailing_zeros(self):
        """Number with trailing zeros."""
        assert reverse_digits(120) == 21
    
    def test_multiple_trailing_zeros(self):
        """Number with multiple trailing zeros."""
        assert reverse_digits(1200) == 21
    
    def test_large_number(self):
        """Large positive number."""
        assert reverse_digits(1234567890) == 987654321
    
    def test_large_negative_number(self):
        """Large negative number."""
        assert reverse_digits(-1234567890) == -987654321
    
    def test_number_ending_in_5(self):
        """Number ending in 5."""
        assert reverse_digits(125) == 521
    
    def test_palindromic_number(self):
        """Palindromic number (121)."""
        assert reverse_digits(121) == 121
    
    def test_palindromic_negative(self):
        """Palindromic negative number."""
        assert reverse_digits(-121) == -121
    
    def test_two_digits(self):
        """Simple two digit number."""
        assert reverse_digits(12) == 21
    
    def test_two_digits_negative(self):
        """Simple two digit negative number."""
        assert reverse_digits(-12) == -21
    
    def test_three_digits(self):
        """Three digit number."""
        assert reverse_digits(123) == 321
    
    def test_three_digits_with_zero(self):
        """Three digit number with zero in middle."""
        assert reverse_digits(102) == 201
    
    def test_number_all_same_digits(self):
        """Number with all same digits."""
        assert reverse_digits(1111) == 1111
    
    def test_number_negative_all_same(self):
        """Negative number with all same digits."""
        assert reverse_digits(-2222) == -2222
    
    def test_ten(self):
        """Number 10 -> 01 = 1."""
        assert reverse_digits(10) == 1
    
    def test_hundred(self):
        """Number 100 -> 001 = 1."""
        assert reverse_digits(100) == 1