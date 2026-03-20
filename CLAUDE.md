# Stock Account Manager

## Architecture

- **Python 3, stdlib only** — no external dependencies
- **CLI** via `argparse` in `main.py`
- **JSON storage** in `data/account.json` (gitignored)

## Project Structure

```
stock-manager/
├── main.py                  # CLI entry point (argparse)
├── models.py                # Dataclasses: Position, Transaction, Account
├── storage.py               # JSON persistence (load/save)
├── commands/
│   ├── __init__.py
│   ├── holdings.py          # add-position, list-positions, remove-position
│   ├── transactions.py      # buy, sell, list-transactions
│   ├── pnl.py               # show-pnl, cash-balance, account-summary
│   └── scenarios.py         # what-if-sold
├── docs/
│   └── USER_MANUAL.md       # Full command reference
├── scripts/
│   └── create_sample_data.py  # Generates test data
└── data/
    ├── .gitkeep
    └── account.json         # Runtime data (gitignored)
```

## Conventions

- Each command module in `commands/` exposes a `register_commands(subparsers)` function
- Tickers are always stored uppercase
- Dates are ISO format strings (YYYY-MM-DD)

## Adding a New Command Module

1. Create `commands/<name>.py` with handler functions and `register_commands(subparsers)`
2. Import and register in `main.py`
3. Run `python scripts/create_sample_data.py` to populate test data

## Testing

```bash
python3 scripts/create_sample_data.py
python3 main.py list-positions
python3 main.py add-position NVDA 10 950.00
python3 main.py list-positions
```
