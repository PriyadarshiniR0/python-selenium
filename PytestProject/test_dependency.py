import pytest

@pytest.mark.dependency()
def test_login():
    assert True,"login true"

@pytest.mark.dependency(depends=["test_login"])
def test_search():
    assert True,"searching is done"

@pytest.mark.dependency(depends=["test_login","test_search"])
def test_cart():
    assert True,"Product is added to cart"


@pytest.mark.dependency(depends=["test_login","test_cart"])
def test_checkout():
    assert True,"checkout done"

