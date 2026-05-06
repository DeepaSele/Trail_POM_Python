import pytest

@pytest.fixture(scope="session")
def precondition():
    print("im in precondition")

@pytest.fixture(scope="function", autouse=True)
def precondition_2():
    print("im in precondition 2")

def test_firstMethods(precondition):
    print("second testcase")

@pytest.mark.sample1
def test_firstMethods_2():
    print("first testcase")

@pytest.mark.sample1
def test_firstMethods_1():
    print("second testcase")