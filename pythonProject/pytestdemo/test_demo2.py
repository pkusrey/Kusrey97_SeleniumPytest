import pytest


@pytest.mark.xfail
@pytest.mark.skip
def test_firstprogram():
    msg = "Hello"
    assert msg == "Hell", f"Text is not matching, {msg}"



@pytest.mark.smoke
def test_program():
    a, b = 100, 90
    assert b+10 == 100, f"Number is not matching, {a} , {b}"
    print("validation completed!!")
