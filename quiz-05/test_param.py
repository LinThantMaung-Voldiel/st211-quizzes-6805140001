import pytest
from mathutils import is_even


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (4, True),
        (6, True),
        (8, True),
        (10, True),
        (1, False),
        (3, False),
        (5, False),
        (7, False),
        (9, False),
    ]
)
def test_is_even(number, expected):
    assert is_even(number) == expected