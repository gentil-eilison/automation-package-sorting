import unittest

from main import sort, is_bulky, is_heavy


class SortPackageTestCase(unittest.TestCase):
    def test_invalid_unit_should_raise_exception(self):
        with self.assertRaises(ValueError):
            sort(-1, -1, -1, -1)
    
    def test_not_heavy_and_bulky_should_be_special(self):
        self.assertEqual(sort(100 ,100 ,1000, 10), "SPECIAL")
    
    def test_heavy_and_not_bulky_should_be_special(self):
        self.assertEqual(sort(1 ,1 ,1, 100), "SPECIAL")
    
    def test_heavy_and_bulky_should_be_rejected(self):
        self.assertEqual(sort(100, 100, 1000, 100), "REJECTED")


class IsBulkyTestCase(unittest.TestCase):
    def test_unit_less_than_150_should_not_be_bulky(self):
        self.assertIs(is_bulky(1, 1, 1), False)
    
    def test_units_150_should_be_bulky(self):
        self.assertIs(is_bulky(150, 150 ,150), True)
    
    def test_volume_equal_to_1_million_should_be_bulky(self):
        self.assertIs(is_bulky(100, 100, 100), True)

    def test_volume_greater_than_1_million_should_be_bulky(self):
        self.assertIs(is_bulky(200, 200, 200), True)


class IsHeavyTestCase(unittest.TestCase):
    def test_mass_equal_to_20_should_be_heavy(self):
        self.assertIs(is_heavy(20), True)
    
    def test_mass_greater_than_20_should_be_heavy(self):
        self.assertIs(is_heavy(21), True)
    
    def test_mass_less_than_20_should_not_be_heavy(self):
        self.assertIs(is_heavy(19), False)


if __name__ == "__main__":
    unittest.main()
