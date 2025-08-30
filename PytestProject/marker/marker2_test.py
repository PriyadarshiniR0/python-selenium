import pytest

def test_one():
    print("first test case")

@pytest.mark.Seoyon
def test_two():
    print("second test case")

def test_four():
    a=7
    assert a < 4
    print("Tae passed")
