import pytest
class TestClass:

    @pytest.fixture()
    def setup(self):
        print("Launch browser")
        print("Open Application")
        yield
        print("Close Application")

    def test_1(self,setup):
        print("TestClass 1")

    def test_2(self,setup):
        print("TestClass 2")
