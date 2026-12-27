import pytest
from mathutils import multiply


@pytest.mark.parametrize("a", [1, 2, 3])
@pytest.mark.parametrize("b", [10, 20, 30, 40])
def test_multiply(a, b):
    assert multiply(a, b) == a * b