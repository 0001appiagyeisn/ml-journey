from ghana import greet

def test_greet():
    assert greet("Ama") == "Akwaaba, Ama!"
    assert greet("Kwadwo") == "Akwaaba, Kwadwo!"