from asser_1 import func

def test_pos():
    assert func(5) == 25
    assert func(6) == 36

def test_neg():
    assert func(-2) == 4
    assert func(-3) == 9

def test_zero():
    assert func(0) == 0        