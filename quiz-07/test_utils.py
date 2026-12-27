
from utils import process


def test_process():
    assert process(21) == 42


def test_process_with_zero():
    assert process(0) == 0


def test_process_with_negative():
    assert process(-5) == -10
