import pytest


@pytest.fixture(params=["Chrome", "Firefox", "Safari"])
def browser(request):
    print(f"\nStarting {request.param}")
    yield request.param
    print(f"Closing {request.param}")


def test_browser(browser):
    print(f"Testing on {browser}")
    assert browser in ["Chrome", "Firefox", "Safari"]