"""Implementation of mtspec/data/prompt_example.yaml, used to keep the prompt example executable."""

MAX_BALANCE = 1_000_000


class InsufficientPointsError(Exception):
    pass


class BalanceLimitError(Exception):
    pass


class PointAccount:
    def __init__(self) -> None:
        self._balance = 0

    def grant(self, points: int) -> None:
        if points < 1:
            raise ValueError("points must be >= 1")
        if self._balance + points > MAX_BALANCE:
            raise BalanceLimitError(f"balance would exceed {MAX_BALANCE}")
        self._balance += points

    def redeem(self, points: int) -> int:
        if points < 1:
            raise ValueError("points must be >= 1")
        if points > self._balance:
            raise InsufficientPointsError(f"balance {self._balance} < {points}")
        self._balance -= points
        return self._balance

    def get_state(self) -> dict:
        return {"balance": self._balance}
