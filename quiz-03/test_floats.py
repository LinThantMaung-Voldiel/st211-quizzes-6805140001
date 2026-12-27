import pytest


def test_float_precision():
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_float_without_approx():
    assert 0.1 + 0.2 != 0.3