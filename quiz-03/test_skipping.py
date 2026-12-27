import pytest
import sys


@pytest.mark.skip(reason="Feature not implemented yet")
def test_future_feature():
    assert False


@pytest.mark.skipif(
    sys.version_info < (3, 8),
    reason="Requires Python 3.8+"
)
def test_needs_modern_python():
    assert True


@pytest.mark.xfail(reason="Known bug: calculation is incorrect")
def test_known_bug():
    assert 1 + 1 == 3