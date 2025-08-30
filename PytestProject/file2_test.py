import pytest

@pytest.mark.regression
@pytest.mark.smoke
def test_one():
    print("first test case")

@pytest.mark.Seoyon
def test_two():
    print("second test case")


@pytest.mark.regression
@pytest.mark.smoke
@pytest.mark.functional
def test_four():
    a=7
    assert a < 4
    print("Tae passed")


@pytest.mark.Seoyon
def test_six():
    assert 10-5 ==5
    print("Test 6 executed")

@pytest.mark.functional
def test_seven():
    print("Test 7")

@pytest.mark.Kim
def test_eight():
    assert 3+2==5
    print("test 8")