import pytest
from main import getWeather,divide, is_prime

def test_getWeather():
    assert getWeather(35) == "It's hot" , "For temp value of 35, expected 'It's hot'"
    assert getWeather(-1) == "It's cold" , "For temp value of -1, expected 'It's cold'"
    assert getWeather(25) == "It's warm" , "For temp value of 25, expected 'It's warm'"

def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
    divide(10,10) == 1 , "Expected 10 divided by 10 to be 1"
    divide(0,10) == 0 , "Expected 0 divided by 10 to be 0"

# Parameterized testing
@pytest.mark.parametrize("num, expected", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, False),
    (7, True),
    (8, False),
    (9, False),
    (10, False),
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected
    