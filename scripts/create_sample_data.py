#!/usr/bin/env python3
"""Generate sample account data for testing."""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from models import Account, Position, Transaction
from storage import save_account

sample = Account(
    cash_balance=25000.00,
    positions=[
        Position(ticker="AAPL", shares=50, avg_cost=178.50, date_added="2025-01-15"),
        Position(ticker="GOOGL", shares=20, avg_cost=141.25, date_added="2025-02-10"),
        Position(ticker="MSFT", shares=30, avg_cost=415.00, date_added="2025-03-01"),
        Position(ticker="TSLA", shares=15, avg_cost=245.75, date_added="2025-03-10"),
    ],
    transactions=[
        Transaction(ticker="AAPL", action="buy", shares=50, price=178.50, date="2025-01-15"),
        Transaction(ticker="GOOGL", action="buy", shares=20, price=141.25, date="2025-02-10"),
        Transaction(ticker="MSFT", action="buy", shares=30, price=415.00, date="2025-03-01"),
        Transaction(ticker="TSLA", action="buy", shares=15, price=245.75, date="2025-03-10"),
    ],
)

save_account(sample)
print("Sample data created successfully!")
print(f"  Cash balance: ${sample.cash_balance:,.2f}")
print(f"  Positions: {len(sample.positions)}")
print(f"  Transactions: {len(sample.transactions)}")
