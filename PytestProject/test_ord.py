import pytest

@pytest.mark.order(3)
@pytest.mark.dependency(depends=["test_login","test_search"])
def test_cart():
    assert True,"Product is added to cart"

@pytest.mark.order(4)
@pytest.mark.dependency(depends=["test_login","test_cart"])
def test_checkout():
    assert True,"checkout done"

@pytest.mark.order(1)
@pytest.mark.dependency()
def test_login():
    assert True,"login true"

@pytest.mark.order(2)
@pytest.mark.dependency(depends=["test_login"])
def test_search():
    assert False,"searching is done"

@pytest.mark.order(5)
@pytest.mark.dependency(depends=["test_login"])
def test_logout():
    assert True




