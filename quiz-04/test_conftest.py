import pytest
def test_fresh_account_balance(fresh_account):
    assert fresh_account.balance == 1000


def test_fresh_account_deposit(fresh_account):
    fresh_account.deposit(500)
    assert fresh_account.balance == 1500

@pytest.mark.parametrize(
    "initial_balance, deposit_amount, expected_balance",
    [
        (100, 50, 150),
        (200, 100, 300),
        (500, 250, 750),
        (1000, 500, 1500),
    ]
)
def test_multiple_deposits(
    initial_balance, deposit_amount, expected_balance
):
    from bank import BankAccount

    account = BankAccount(initial_balance)
    account.deposit(deposit_amount)

    assert account.balance == expected_balance