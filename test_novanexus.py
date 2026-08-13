# test_novanexus.py
"""
Tests for NovaNexus module.
"""

import unittest
from novanexus import NovaNexus

class TestNovaNexus(unittest.TestCase):
    """Test cases for NovaNexus class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NovaNexus()
        self.assertIsInstance(instance, NovaNexus)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NovaNexus()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
