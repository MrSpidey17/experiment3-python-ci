from app import add


def test_add():
    assert add(5, 10) == 15


def test_add_negative():
    assert add(-2, 2) == 0
