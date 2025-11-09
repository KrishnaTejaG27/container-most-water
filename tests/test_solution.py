import pytest
from solution import max_area

def test_example():
    assert max_area([1,8,6,2,5,4,8,3,7]) == 49

def test_small():
    assert max_area([1,1]) == 1

def test_increasing():
    assert max_area([1,2,3,4,5]) == 6

def test_decreasing():
    assert max_area([5,4,3,2,1]) == 6

def test_plateau():
    assert max_area([4,4,4,4,4]) == 16

def test_zero_height():
    assert max_area([0,0,0,2,0,2,0]) == 8
