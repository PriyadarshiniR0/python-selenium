import pytest


def test_five():
    assert 10+5 == 10
    print("five is executed")

@pytest.mark.Seoyon
def test_six():
    assert 10-5 ==5
    print("Test 6 executed")

def seven():
    print("Test 7")

@pytest.mark.Kim
def test_eight():
    assert 3+2==5
    print("test 8")