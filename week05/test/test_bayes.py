from malaria_checker import bayes

def test_malaria():
    assert round(bayes(0.05,0.9,0.1),2) == 0.32

def test_allergy():
    assert round(bayes(0.01, 0.8, 0.1),4) == 0.0748

def test_edges():
    assert bayes(0,0.9,0.1) == 0
    assert bayes(1,0.9,0.1) == 1