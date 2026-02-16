import pytest
class TestClass:

    @pytest.mark.parametrize('num1,num2',[(1,2),(2,3),(10,10),(12,13)])
    def test_calculate(self,num1,num2):
         assert num1 == num2
