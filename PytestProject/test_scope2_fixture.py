import pytest

@pytest.fixture(scope='function')
def setup():
    print("Open the browser")
    print("Launch the application")#pretask-->set-up
    print("Maximize the window")
    yield
    print("Click the login button")#post-task--->teardown
    print("close the browser")


@pytest.mark.usefixtures("setup")
def test_login():
    print("It is the actual test  case with invalid input and password")


def test_login1():
    print("It is the actual test  case with valid input and password")


def test_login2():
    print("It is the actual test  case with invalid input and valid password")


def test_login3():
    print("It is the actual test  case with valid input and invalid password")




