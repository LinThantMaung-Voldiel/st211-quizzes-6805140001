import pytest
from bank import BankAccount


# Function-scoped fixture
@pytest.fixture
def account():
    return BankAccount(100)


# Fixture with setup and teardown
@pytest.fixture
def account_with_cleanup():
    print("\nSetting up bank account")
    account = BankAccount(200)

    yield account

    print("Cleaning up bank account")


# Module-scoped fixture
@pytest.fixture(scope="module")
def shared_account():
    print("\nCreating shared account")
    account = BankAccount(500)

    yield account

    print("Destroying shared account")


# Basic bank account tests
def test_deposit(account):
    account.deposit(50)
    assert account.balance == 150


def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70


def test_initial_balance(account):
    assert account.balance == 100


def test_account_with_cleanup(account_with_cleanup):
    account_with_cleanup.deposit(50)
    assert account_with_cleanup.balance == 250


# Shared account tests
def test_shared_account_deposit(shared_account):
    shared_account.deposit(100)
    assert shared_account.balance == 600


def test_shared_account_withdraw(shared_account):
    shared_account.withdraw(50)
    assert shared_account.balance == 550