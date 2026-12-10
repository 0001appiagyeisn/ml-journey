from even import is_even

def test_even():
    assert is_even(4) == True

def test_odd():
    assert is_even(7) == False

def test_zero():
    assert is_even(0) == True

