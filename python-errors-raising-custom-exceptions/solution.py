from collections.abc import Callable
from typing import Any


class InsufficientFundsError(Exception):
    """
    Raised when a withdrawal exceeds the balance.

    __init__(self, balance, requested):
        Call the parent's __init__ (through super()) with the
        message
            f"balance {balance} is less than {requested}"
        and store `balance` and `requested` as attributes.
    """

    def __init__(self, balance: Any, requested: Any) -> None:
        super().__init__(f"balance {balance} is less than {requested}")
        self.balance=balance
        self.requested=requested


def withdraw(balance: float, amount: float) -> float:
    """
    Return balance - amount.
      - If `amount` is not positive (<= 0), raise a ValueError
        with the message "amount must be positive".
      - If `amount` is greater than `balance`, raise
        InsufficientFundsError(balance, amount).
    """
    if amount<=0:
        raise ValueError("amount must be positive")
    if amount>balance:
        raise InsufficientFundsError(balance,amount)
    return balance-amount


def parse_positive_int(text: str) -> int:
    """
    Convert `text` to an int with int().
      - If the conversion fails, raise a ValueError with the
        message f"not an integer: {text!r}", CHAINED from the
        original ValueError (use `raise ... from original`).
      - If the number is not positive (<= 0), raise a ValueError
        with the message f"not positive: {text!r}".
    Otherwise return the int.
    """
    try:
        value=int(text)
    except ValueError as original:
        raise ValueError(f"not an integer: {text!r}") from original
    if value<=0:
        raise ValueError(f"not positive: {text!r}")
    return value


def log_and_reraise(func: Callable[..., Any], log: list) -> Any:
    """
    Call `func()` with no arguments and return its result. If it
    raises any Exception, append str(exception) to `log` and then
    re-raise the SAME exception with a bare `raise`.
    """
    try:
        result=func()
    except Exception as exception:
        log.append(str(exception))
        raise
    return result

def check_sorted(values: list) -> None:
    """
    Using an assert statement, assert that `values` is in
    non-decreasing order, with the message "not sorted". Return
    nothing when it is sorted.
    """
    assert all(values[i]<=values[i+1] for i in range(len(values)-1)),"not sorted"
