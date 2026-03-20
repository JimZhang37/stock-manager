# Stock Manager

A command-line stock portfolio tracker — and a live demo of **parallel Claude Code sessions** building a project via git worktrees.

---

## What This Is

Two things in one:

1. **A stock portfolio CLI** — track positions, record buy/sell transactions, view P&L, and run what-if scenarios. Pure Python 3, no external dependencies.

2. **A Claude Code subagent demo** — the entire codebase was built by 4 parallel Claude Code subagents, each working in an isolated git worktree, merging into `main` when done. See [How It Was Built](#how-it-was-built).

---

## Quick Start

```bash
git clone <repo-url>
cd stock-manager

# Generate sample portfolio data
python3 scripts/create_sample_data.py

# Try some commands
python3 main.py list-positions
python3 main.py buy NVDA 5 950.00
python3 main.py show-pnl
python3 main.py what-if-sold AAPL 200.00
```

---

## Commands

| Command | Description |
|---------|-------------|
| `add-position <ticker> <shares> <price>` | Add a new stock position at a given cost basis |
| `list-positions` | Show all current holdings |
| `remove-position <ticker>` | Remove a position entirely |
| `buy <ticker> <shares> <price>` | Buy shares (deducts from cash, updates avg cost) |
| `sell <ticker> <shares> <price>` | Sell shares (adds to cash, removes if fully sold) |
| `list-transactions` | Show full transaction history |
| `show-pnl` | Show unrealized P&L for all positions |
| `cash-balance` | Show current cash balance |
| `account-summary` | Show cash + portfolio value + total account value |
| `what-if-sold <ticker> <price>` | Hypothetical P&L if you sold a position at a given price |

For full usage with examples, see [`docs/USER_MANUAL.md`](docs/USER_MANUAL.md).

---

## How It Was Built

This project was built across **4 Claude Code sessions**, three of which ran **in parallel**, each agent working in an isolated git worktree.

### Session Layout

```
main ────────────────────────────────────────────────── v1.0
      │         │         │              │
  session/1  session/2  session/3    session/4
  (scaffold) (txns)    (pnl)         (scenarios)
      │         │         │
      └─────────┴─────────┘  ← merged in parallel batch
                               session/4 merged after
```

### How the Agents Worked

Each subagent was launched via the Claude Code `Agent` tool with `mode: bypassPermissions`. Sessions 1, 2, and 3 were dispatched **in a single parallel batch** (three concurrent `Agent` tool calls in one message). Session 4 was launched **sequentially** after the parallel batch completed.

Each agent autonomously:
1. Created a git branch and worktree (`git worktree add`)
2. Wrote its assigned module(s)
3. Ran tests and fixed issues
4. Committed and merged back to `main`
5. Cleaned up the worktree

This is **subagent-driven development** — not a team or shared message-passing system. Subagents are fire-and-forget: each returns a single result when done.

### Session Assignments

| Session | Branch | Work |
|---------|--------|------|
| 1 | `session/1` | Project scaffold — `models.py`, `storage.py`, `commands/holdings.py`, `main.py` |
| 2 | `session/2` | Transaction commands — `commands/transactions.py` (`buy`, `sell`, `list-transactions`) |
| 3 | `session/3` | P&L commands — `commands/pnl.py` (`show-pnl`, `cash-balance`, `account-summary`) |
| 4 | `session/4` | Scenario commands — `commands/scenarios.py` (`what-if-sold`) |

---

## Architecture

```
stock-manager/
├── main.py                     # CLI entry point (argparse)
├── models.py                   # Dataclasses: Position, Transaction, Account
├── storage.py                  # JSON persistence (load/save)
├── commands/
│   ├── __init__.py
│   ├── holdings.py             # add-position, list-positions, remove-position
│   ├── transactions.py         # buy, sell, list-transactions
│   ├── pnl.py                  # show-pnl, cash-balance, account-summary
│   └── scenarios.py            # what-if-sold
├── scripts/
│   └── create_sample_data.py   # Generates test data in data/account.json
└── data/
    ├── .gitkeep
    └── account.json            # Runtime data (gitignored)
```

**Data model:**
- `Account` — holds `cash_balance`, a list of `Position`s, and a list of `Transaction`s
- `Position` — `ticker`, `shares`, `avg_cost`, `date_added`
- `Transaction` — `ticker`, `action` (buy/sell), `shares`, `price`, `date`

Storage is a single `data/account.json` file. No database required.

---

## Adding Commands

1. Create `commands/<name>.py` with handler functions and `register_commands(subparsers)`
2. Import and call it in `main.py`
3. Run `python3 scripts/create_sample_data.py` to reset test data

Pattern from an existing module:

```python
def my_command(args):
    account = load_account()
    # ... do work ...
    save_account(account)

def register_commands(subparsers):
    cmd = subparsers.add_parser("my-command", help="Does something")
    cmd.add_argument("ticker", help="Stock ticker")
    cmd.set_defaults(func=my_command)
```
