from dataclasses import dataclass, field, asdict
from datetime import date
from typing import Optional


@dataclass
class Position:
    ticker: str
    shares: float
    avg_cost: float
    date_added: str  # ISO format date string

    def market_value(self, current_price: float) -> float:
        return self.shares * current_price

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Position":
        return cls(**data)


@dataclass
class Transaction:
    ticker: str
    action: str  # "buy" or "sell"
    shares: float
    price: float
    date: str  # ISO format date string
    total: float = 0.0

    def __post_init__(self):
        self.total = self.shares * self.price

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(**data)


@dataclass
class Account:
    cash_balance: float = 10000.0
    positions: list[Position] = field(default_factory=list)
    transactions: list[Transaction] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "cash_balance": self.cash_balance,
            "positions": [p.to_dict() for p in self.positions],
            "transactions": [t.to_dict() for t in self.transactions],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        return cls(
            cash_balance=data.get("cash_balance", 10000.0),
            positions=[Position.from_dict(p) for p in data.get("positions", [])],
            transactions=[Transaction.from_dict(t) for t in data.get("transactions", [])],
        )
