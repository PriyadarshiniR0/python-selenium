import pytest

def one():
    print("one is executed")

def test_wo():
    n=25
    assert n>24
    print("test case two")

def three():
    print("three is executed")

@pytest.mark.Kim
def test_our():
    s='Kim'
    assert type(s)==str
    print("test case our")