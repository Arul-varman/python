
import pytest
class TestSkip:

    def test_LoginByEmail(self):
        print("This is login By Email")
        assert True == True

    @pytest.mark.skip

    def test_LoginByFacebook(self):
        print("This is login By Facebook")
        assert True == True


    def test_SignupByEmail(self):
        print("This is signup By Email")
        assert True==True

    @pytest.mark.skip

    def test_SignupByFacebook(self):
        print("This is signup By Facebook")
        assert True==True

