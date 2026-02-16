import pytest
class TestGrouping:
    @pytest.mark.sanity
    def test_LoginbyEmail(self):
        print("This is Login by Email")
        assert True

    @pytest.mark.sanity
    def test_LoginbyFB(self):
        print("This is Login by Facebook")
        assert True

    @pytest.mark.sanity
    def test_LoginbyTwitter(self):
        print("This is Login by Twitter")
        assert True

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_signupbyEmail(self):
        print("This is Signup by Email")
        assert True

    @pytest.mark.regression
    def test_signupbyFB(self):
        print("This is Signup by Facebook")
        assert True

    @pytest.mark.regression
    def test_signupbyTwitter(self):
        print("This is Signup by Twitter")
        assert True

