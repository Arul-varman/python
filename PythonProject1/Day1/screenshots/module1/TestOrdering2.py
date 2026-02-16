import pytest
class TestOrdering:

    def test_methodA(self):
        print("This is method A")

    def test_methodB(self):
        print("This is method B")


    def test_methodC(self):
        print("This is method C")

    @pytest.mark.run(order=1)
    def test_methodD(self):
        print("This is method D")
    @pytest.mark.order(1)

    def test_methodE(self):
        print("This is method E")