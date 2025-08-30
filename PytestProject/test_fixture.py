import pytest

@pytest.fixture()
def setup():
    print("Open the browser")
    print("Launch the application")#pretask-->set-up
    print("Maximize the window")
    yield
    print("Click the login button")#post-task--->teardown
    print("close the browser")


def test_login(setup):
    print("It is the actual test  case with invalid input and password")


def test_login1(setup):
    print("It is the actual test  case with valid input and password")


def test_login2(setup):
    print("It is the actual test  case with invalid input and valid password")


def test_login3(setup):
    print("It is the actual test  case with valid input and invalid password")




