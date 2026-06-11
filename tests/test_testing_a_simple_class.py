from lib.testing_a_simple_class import *

def test_highvalue_first_value_higher():
    highvalue = HighValue(5, 2)
    result = highvalue.get_highest()
    assert result == "First value is higher"

def test_highvalue_second_value_higher():
    highvalue = HighValue(2, 5)
    result = highvalue.get_highest()
    assert result == "Second value is higher"

def test_highvalue_equal_values():
    highvalue = HighValue(5, 5)
    result = highvalue.get_highest()
    assert result == "Values are equal"

def test_highvalue_increases_first_value():
    highvalue = HighValue(2, 5)
    add_func = highvalue.add(5, "first")
    result = highvalue.get_highest()
    assert result == "First value is higher"

def test_highvalue_increases_second_value():
    highvalue = HighValue(5, 2)
    add_func = highvalue.add(5, "second")
    result = highvalue.get_highest()
    assert result == "Second value is higher"