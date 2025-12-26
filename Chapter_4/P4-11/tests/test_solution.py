import pytest
import sys
import os
import importlib.util

# Import module with hyphen in name
spec = importlib.util.spec_from_file_location("mod_4_11", os.path.join(os.path.dirname(__file__), "../4-11.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
Rectangle = mod.Rectangle
intersect_rectangles = mod.intersect_rectangles


class TestRectangleIntersection:
    """20 comprehensive test cases for rectangle intersection."""
    
    def test_overlapping_rectangles(self):
        """Two rectangles with clear overlap."""
        r1 = Rectangle(0, 0, 2, 2)
        r2 = Rectangle(1, 1, 3, 3)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(1, 1, 2, 2)
    
    def test_no_intersection_separated(self):
        """Two rectangles far apart."""
        r1 = Rectangle(0, 0, 1, 1)
        r2 = Rectangle(2, 2, 3, 3)
        assert intersect_rectangles(r1, r2) is None
    
    def test_touching_edges_horizontal(self):
        """Rectangles touching along vertical edge."""
        r1 = Rectangle(0, 0, 1, 1)
        r2 = Rectangle(1, 0, 2, 1)
        assert intersect_rectangles(r1, r2) is None
    
    def test_touching_edges_vertical(self):
        """Rectangles touching along horizontal edge."""
        r1 = Rectangle(0, 0, 2, 1)
        r2 = Rectangle(0, 1, 2, 2)
        assert intersect_rectangles(r1, r2) is None
    
    def test_touching_corner(self):
        """Rectangles touching at corner."""
        r1 = Rectangle(0, 0, 1, 1)
        r2 = Rectangle(1, 1, 2, 2)
        assert intersect_rectangles(r1, r2) is None
    
    def test_one_inside_other(self):
        """One rectangle completely inside another."""
        r1 = Rectangle(0, 0, 4, 4)
        r2 = Rectangle(1, 1, 2, 2)
        result = intersect_rectangles(r1, r2)
        assert result == r2
    
    def test_identical_rectangles(self):
        """Two identical rectangles."""
        r1 = Rectangle(0, 0, 2, 2)
        result = intersect_rectangles(r1, r1)
        assert result == r1
    
    def test_negative_coordinates(self):
        """Overlap with negative coordinates."""
        r1 = Rectangle(-2, -2, 0, 0)
        r2 = Rectangle(-1, -1, 1, 1)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(-1, -1, 0, 0)
    
    def test_all_negative_coordinates(self):
        """Both rectangles in negative space."""
        r1 = Rectangle(-4, -4, -1, -1)
        r2 = Rectangle(-3, -3, -2, -2)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(-3, -3, -2, -2)
    
    def test_partial_overlap_horizontal(self):
        """Partial horizontal overlap."""
        r1 = Rectangle(0, 0, 3, 2)
        r2 = Rectangle(2, 0, 4, 2)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(2, 0, 3, 2)
    
    def test_partial_overlap_vertical(self):
        """Partial vertical overlap."""
        r1 = Rectangle(0, 0, 2, 3)
        r2 = Rectangle(0, 2, 2, 4)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(0, 2, 2, 3)
    
    def test_large_containing_small(self):
        """Large rectangle containing smaller one."""
        r1 = Rectangle(-10, -10, 10, 10)
        r2 = Rectangle(-5, -5, 5, 5)
        result = intersect_rectangles(r1, r2)
        assert result == r2
    
    def test_overlap_at_origin(self):
        """Two rectangles overlapping at origin."""
        r1 = Rectangle(-1, -1, 1, 1)
        r2 = Rectangle(0, 0, 2, 2)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(0, 0, 1, 1)
    
    def test_left_right_overlap(self):
        """Left rectangle overlapping right portion."""
        r1 = Rectangle(0, 0, 3, 1)
        r2 = Rectangle(2, 0, 5, 1)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(2, 0, 3, 1)
    
    def test_bottom_top_overlap(self):
        """Bottom rectangle overlapping top portion."""
        r1 = Rectangle(0, 0, 2, 3)
        r2 = Rectangle(0, 2, 2, 5)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(0, 2, 2, 3)
    
    def test_swapped_arguments(self):
        """Test with arguments in reverse order."""
        r1 = Rectangle(1, 1, 3, 3)
        r2 = Rectangle(0, 0, 2, 2)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(1, 1, 2, 2)
    
    def test_single_point_no_area(self):
        """Rectangles touching at a point (no area)."""
        r1 = Rectangle(0, 0, 1, 1)
        r2 = Rectangle(1, 1, 2, 2)
        assert intersect_rectangles(r1, r2) is None
    
    def test_line_no_area_horizontal(self):
        """Rectangles overlapping along a line (no area)."""
        r1 = Rectangle(0, 0, 2, 1)
        r2 = Rectangle(1, 1, 3, 2)
        assert intersect_rectangles(r1, r2) is None
    
    def test_diagonal_overlap_minimal(self):
        """Minimal diagonal overlap."""
        r1 = Rectangle(0, 0, 2, 2)
        r2 = Rectangle(1.5, 1.5, 3, 3)  # Using float coordinates
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(1.5, 1.5, 2, 2)
    
    def test_complex_overlap(self):
        """Complex overlapping scenario."""
        r1 = Rectangle(-5, -3, 10, 8)
        r2 = Rectangle(0, 0, 15, 5)
        result = intersect_rectangles(r1, r2)
        assert result == Rectangle(0, 0, 10, 5)