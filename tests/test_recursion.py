from solutions.recursion import *

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6
    assert factorial(5) == 120
    assert factorial(7) == 5040


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(6) == 8
    assert fibonacci(10) == 55



def test_sum_list():
    assert sum_list([]) == 0
    assert sum_list([1]) == 1
    assert sum_list([1, 2, 3]) == 6
    assert sum_list([5, -2, 7]) == 10
    assert sum_list([10, 20, 30, 40]) == 100



def test_reverse_string():
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("abc") == "cba"
    assert reverse_string("hello") == "olleh"
    assert reverse_string("recursion") == "noisrucer"



def test_flatten_list():
    assert flatten_list([]) == []
    assert flatten_list([1, 2, 3]) == [1, 2, 3]
    assert flatten_list([1, [2, 3]]) == [1, 2, 3]
    assert flatten_list([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
    assert flatten_list([[1], [[2]], [[[3]]]]) == [1, 2, 3]

