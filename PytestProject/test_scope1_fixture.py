import pytest

@pytest.fixture(scope='class')
def setup():
    print("Open the browser")
    print("Launch the application")#pretask-->set-up
    print("Maximize the window")
    yield
    print("Click the login button")#post-task--->teardown
    print("close the browser")


@pytest.mark.usefixtures("setup")
class TestFixture:
    def test_login(self):
        print("It is the actual test  case with invalid input and password")


    def test_login1(self):
        print("It is the actual test  case with valid input and password")


@pytest.mark.usefixtures("setup")
class TestCase:
    def test_login2(self):
        print("It is the actual test  case with invalid input and valid password")


    def test_login3(self):
        print("It is the actual test  case with valid input and invalid password")




