import pytest
from bank import BankAccount


@pytest.fixture
def fresh_account():
    return BankAccount(1000)