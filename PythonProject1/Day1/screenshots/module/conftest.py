import pytest
@pytest.fixture()
def setup():
    print("Launch browser")
    yield
    print("close Application")