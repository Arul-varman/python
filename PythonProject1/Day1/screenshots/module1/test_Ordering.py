import pytest
class TestOrdering:
    @pytest.mark.third
    def test_methodA(self):
        print("This is method A")

    def test_methodB(self):
        print("This is method B")
    @pytest.mark.first

    def test_methodC(self):
        print("This is method C")
    @pytest.mark.second

    def test_methodD(self):
        print("This is method D")

    def test_methodE(self):
        print("This is method E")