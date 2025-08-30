import pytest


@pytest.mark.order(2)
def test_cart():
    assert True,"Product is added to cart"


@pytest.mark.order(3)
def test_checkout():
    assert True,"checkout done"

@pytest.mark.order(1)
def test_login():
    assert True,"login true"

@pytest.mark.order(4)
def test_search():
    assert False,"searching is done"


