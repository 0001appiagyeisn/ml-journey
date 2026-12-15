from stats import mean, median, std_dev

data = [23, 31, 27, 45, 29, 33, 120]

def test_mean():
    assert mean(data) == 44

def test_median():
    assert median(data) == 31
    assert median([1,2,3,4]) == 2.5

def test_sd():
    assert round(std_dev(data),2) == 31.67

