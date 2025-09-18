import pytest

@pytest.mark.setexample
def test_file_exmaple1():
    input_value = 5
    assert input_value*5 == 25, f"[FAIL] WRONG VALUE {input_value*5}, {25}"
import pytest


@pytest.mark.webtest
def test_send_http():
    pass  # perform some webtest test for your app


@pytest.mark.device(serial="123")
def test_something_quick():
    pass


@pytest.mark.device(serial="abc")
def test_another():
    pass


class TestClass:
    def test_method(self):
        pass