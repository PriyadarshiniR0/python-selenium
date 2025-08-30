import pytest

@pytest.fixture(scope='class',autouse=True)
def setup():
    print("Open the browser")
    print("Launch the application")#pretask-->set-up
    print("Maximize the window")
    yield
    print("Click the login button")#post-task--->teardown
    print("close the browser")