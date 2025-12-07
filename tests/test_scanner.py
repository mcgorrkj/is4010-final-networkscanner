import pytest
from src.main import get_vendor

# A fake lookup class to simulate the library
class MockLookup:
    def lookup(self, mac):
        if mac == "00:00:00:00:00:00":
            return "Test Corp"
        raise Exception("Not found")

def test_get_vendor_success():
    """Test that we can identify a vendor correctly."""
    mock = MockLookup()
    result = get_vendor("00:00:00:00:00:00", lookup_obj=mock)
    assert result == "Test Corp"

def test_get_vendor_unknown():
    """Test that unknown MACs return 'Unknown' instead of crashing."""
    mock = MockLookup()
    # This MAC will raise an exception in our mock, forcing the 'except' block in main.py
    result = get_vendor("FF:FF:FF:FF:FF:FF", lookup_obj=mock)
    assert result == "Unknown"
