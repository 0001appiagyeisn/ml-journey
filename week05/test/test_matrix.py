from matrix import add,transpose,mat_mul

def test_add():
    assert add([[1, 2], [3, 4]], [[10, 20], [30, 40]]) == [[11, 22], [33, 44]]

def test_transpose():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

def test_mat_mul():
    assert  mat_mul([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]

def test_identity():
    a =  [[1, 2], [3, 4]]
    mat_mul(a, [[1, 0], [0, 1]]) == a