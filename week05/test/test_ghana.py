import pytest
from ghana import greet,cedis

def test_greet():
    assert greet("Ama") == "Akwaaba, Ama!"
    assert greet("Kwadwo") == "Akwaaba, Kwadwo!"


def test_cedis_text():
    with pytest.raises(ValueError):
        cedis("abc")

def test_cedis():
    assert cedis(1234.5) == "GH₵ 1,234.50"
    assert cedis(0) == "GH₵ 0.00"