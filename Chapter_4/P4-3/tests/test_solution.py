import pytest
import sys
import os
import importlib.util

# Import module with hyphen in name
spec = importlib.util.spec_from_file_location("mod_4_3", os.path.join(os.path.dirname(__file__), "../4-3.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
reverse_bits = mod.reverse_bits

    
class TestReverseBits:
    """20 comprehensive test cases for reverse_bits function."""
    
    def test_zero(self):
        """Test with zero."""
        assert reverse_bits(0) == 0
    
    def test_all_ones_64bit(self):
        """Test with all 64 bits set."""
        assert reverse_bits((1 << 64) - 1) == (1 << 64) - 1
    
    def test_single_bit_position_0(self):
        """Single bit at LSB becomes MSB."""
        assert reverse_bits(1) == 2**63
    
    def test_single_bit_position_63(self):
        """Single bit at MSB becomes LSB."""
        assert reverse_bits(1 << 63) == 1
    
    def test_single_bit_position_32(self):
        """Single bit at middle becomes middle."""
        assert reverse_bits(1 << 32) == 1 << 31
    
    def test_power_of_two_2(self):
        """Test with 2 (binary: 10)."""
        assert reverse_bits(2) == 1 << 62
    
    def test_power_of_two_4(self):
        """Test with 4 (binary: 100)."""
        assert reverse_bits(4) == 1 << 61
    
    def test_power_of_two_8(self):
        """Test with 8 (binary: 1000)."""
        assert reverse_bits(8) == 1 << 60
    
    def test_first_two_bits(self):
        """Test with 3 (binary: 11)."""
        assert reverse_bits(3) == (1 << 63) | (1 << 62)
    
    def test_first_four_bits(self):
        """Test with 0xF (binary: 1111)."""
        assert reverse_bits(0xF) == 0xF << 60
    
    def test_last_four_bits(self):
        """Test with last 4 bits set."""
        assert reverse_bits(0xF000000000000000) == 0xF
    
    def test_alternating_ones(self):
        """Test alternating 1s pattern."""
        assert reverse_bits(0xAAAAAAAAAAAAAAAA) == 0x5555555555555555
    
    def test_alternating_twos(self):
        """Test alternating pattern (opposite)."""
        assert reverse_bits(0x5555555555555555) == 0xAAAAAAAAAAAAAAAA
    
    def test_first_32_bits(self):
        """Test with first 32 bits set."""
        assert reverse_bits(0xFFFFFFFF00000000) == 0xFFFFFFFF
    
    def test_last_32_bits(self):
        """Test with last 32 bits set."""
        assert reverse_bits(0xFFFFFFFF) == 0xFFFFFFFF00000000
    
    def test_problem_example(self):
        """Test example from problem statement."""
        input_val = int('1111000000000000000000000001', 2)
        expected = int('1000000000000000000000000001111', 2)
        assert reverse_bits(input_val) == expected
    
    def test_middle_single_bit(self):
        """Test bit at position 31."""
        assert reverse_bits(1 << 31) == 1 << 32
    
    def test_byte_pattern(self):
        """Test single byte set."""
        assert reverse_bits(0xFF) == 0xFF00000000000000
    
    def test_two_bytes(self):
        """Test two bytes set."""
        assert reverse_bits(0xFFFF) == 0xFFFF000000000000
    
    def test_complex_pattern(self):
        """Test complex pattern."""
        assert reverse_bits(0x123456789ABCDEF0) == 0x0F7B3D591E6A2C48