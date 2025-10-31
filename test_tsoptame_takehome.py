import pytest
from tsoptame_takehome import sort, STANDARD, SPECIAL, REJECTED


class TestStandardPackages:
    """Packages that are neither bulky nor heavy"""

    def test_small_light_package(self):
        assert sort(10, 10, 10, 5) == STANDARD

    def test_just_under_all_thresholds(self):
        assert sort(99, 99, 99, 19) == STANDARD

    def test_normal_box(self):
        assert sort(50, 30, 20, 10) == STANDARD


class TestBulkyPackages:
    """Packages that are bulky but not heavy"""

    def test_one_dimension_at_threshold(self):
        assert sort(150, 10, 10, 10) == SPECIAL

    def test_one_dimension_over_threshold(self):
        assert sort(200, 50, 50, 10) == SPECIAL

    def test_volume_at_threshold(self):
        # 100 * 100 * 100 = 1,000,000
        assert sort(100, 100, 100, 10) == SPECIAL

    def test_volume_over_threshold(self):
        assert sort(101, 100, 100, 10) == SPECIAL

    def test_just_under_volume_threshold(self):
        # 99 * 100 * 100 = 990,000
        assert sort(99, 100, 100, 10) == STANDARD


class TestHeavyPackages:
    """Packages that are heavy but not bulky"""

    def test_mass_at_threshold(self):
        assert sort(10, 10, 10, 20) == SPECIAL

    def test_mass_over_threshold(self):
        assert sort(50, 50, 50, 25) == SPECIAL


class TestRejectedPackages:
    """Packages that are both bulky and heavy"""

    def test_bulky_dimension_and_heavy(self):
        assert sort(150, 50, 50, 20) == REJECTED

    def test_bulky_volume_and_heavy(self):
        assert sort(100, 100, 100, 25) == REJECTED

    def test_both_thresholds_exactly(self):
        assert sort(150, 10, 10, 20) == REJECTED


class TestEdgeCases:
    """Boundary conditions and edge cases"""

    def test_all_dimensions_equal_at_150(self):
        # All at boundary, volume way over
        assert sort(150, 150, 150, 10) == SPECIAL

    def test_dimension_order_irrelevant(self):
        # Should get same result regardless of order
        assert sort(150, 10, 20, 5) == SPECIAL
        assert sort(10, 150, 20, 5) == SPECIAL
        assert sort(10, 20, 150, 5) == SPECIAL

    def test_very_small_package(self):
        assert sort(1, 1, 1, 1) == STANDARD

    def test_extremely_large_dimension(self):
        assert sort(10000, 1, 1, 5) == SPECIAL


class TestInputValidation:
    """Test invalid inputs"""

    def test_negative_dimension(self):
        with pytest.raises(ValueError):
            sort(-10, 10, 10, 10)

    def test_negative_mass(self):
        with pytest.raises(ValueError):
            sort(10, 10, 10, -5)

    def test_zero_dimension(self):
        with pytest.raises(ValueError):
            sort(0, 10, 10, 10)

    def test_zero_mass(self):
        with pytest.raises(ValueError):
            sort(10, 10, 10, 0)

    def test_all_zeros(self):
        with pytest.raises(ValueError):
            sort(0, 0, 0, 0)
