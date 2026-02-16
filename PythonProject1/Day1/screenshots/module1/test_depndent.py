import pytest

class TestClass:
    @pytest.mark.dependency()
    def test_OpenApp(self):
        assert True

    @pytest.mark.dependency(depends=['TestClass::test_OpenApp'])

    def test_login(self):
        assert True
    @pytest.mark.dependency(depends=['TestClass::test_login'])
    def test_search(self):
        assert False

    @pytest.mark.dependency(depends=['TestClass::test_search', 'TestClass::test_login'])

    def test_advsearch(self):
        assert True

    @pytest.mark.dependency(depends=['TestClass::test_advsearch'])

    def test_logout(self):
        assert True