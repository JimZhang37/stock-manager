# Stock Manager — User Manual

Complete reference for all commands, data model, and the worktree workflow used to build this project.

---

## Installation / Setup

**Requirements:** Python 3.6+ (stdlib only, no pip install needed)

```bash
git clone <repo-url>
cd stock-manager

# Create sample portfolio data (required before first run)
python3 scripts/create_sample_data.py
```

The sample data script creates `data/account.json` with a starting cash balance, a few positions (AAPL, MSFT, GOOGL), and some example transactions.

---

## Data Model

### Account

The top-level container stored in `data/account.json`.

| Field | Type | Description |
|-------|------|-------------|
| `cash_balance` | float | Available cash |
| `positions` | list | Current stock holdings |
| `transactions` | list | Full history of buys and sells |

### Position

| Field | Type | Description |
|-------|------|-------------|
| `ticker` | string | Uppercase ticker symbol (e.g. `AAPL`) |
| `shares` | float | Number of shares held |
| `avg_cost` | float | Average cost per share |
| `date_added` | string | ISO date when position was opened (YYYY-MM-DD) |

### Transaction

| Field | Type | Description |
|-------|------|-------------|
| `ticker` | string | Uppercase ticker symbol |
| `action` | string | `"buy"` or `"sell"` |
| `shares` | float | Number of shares transacted |
| `price` | float | Price per share |
| `date` | string | ISO date of transaction (YYYY-MM-DD) |
| `total` | float | Computed: `shares × price` |

---

## Holdings Commands

### `add-position`

Add a new stock position at a given cost basis. Does **not** deduct cash.

```
python3 main.py add-position <ticker> <shares> <price>
```

**Arguments:**
- `ticker` — stock symbol (case-insensitive, stored uppercase)
- `shares` — number of shares
- `price` — purchase price per share (cost basis)

**Example:**
```
$ python3 main.py add-position NVDA 10 950.00
Added position: 10.00 shares of NVDA @ $950.00
```

If the ticker already exists, the command will prompt you to use `buy` instead.

---

### `list-positions`

Show all current holdings.

```
python3 main.py list-positions
```

**Example output:**
```
Ticker        Shares   Avg Cost   Date Added
--------------------------------------------
AAPL          100.00     150.00   2024-01-15
MSFT           50.00     380.00   2024-01-15
GOOGL          25.00    2800.00   2024-01-15
```

---

### `remove-position`

Remove a position entirely from the account. Does **not** add cash.

```
python3 main.py remove-position <ticker>
```

**Example:**
```
$ python3 main.py remove-position NVDA
Removed position in NVDA.
```

---

## Transaction Commands

### `buy`

Buy shares of a stock. Deducts cost from cash balance. If the position already exists, updates the average cost using a weighted average.

```
python3 main.py buy <ticker> <shares> <price>
```

**Example:**
```
$ python3 main.py buy AAPL 10 155.00
Bought 10.00 shares of AAPL @ $155.00 (total: $1,550.00)
Cash balance: $48,450.00
```

If you have insufficient cash:
```
$ python3 main.py buy TSLA 100 900.00
Insufficient cash. Need $90,000.00 but only have $48,450.00.
```

---

### `sell`

Sell shares of a stock. Adds proceeds to cash balance. If all shares are sold, the position is removed.

```
python3 main.py sell <ticker> <shares> <price>
```

**Example:**
```
$ python3 main.py sell AAPL 20 160.00
Sold 20.00 shares of AAPL @ $160.00 (total: $3,200.00)
Cash balance: $51,650.00
```

---

### `list-transactions`

Show the full transaction history in chronological order.

```
python3 main.py list-transactions
```

**Example output:**
```
Date         Action  Ticker        Shares      Price        Total
--------------------------------------------------------------
2024-01-15   buy     AAPL          100.00     150.00    15000.00
2024-01-15   buy     MSFT           50.00     380.00    19000.00
2024-01-15   buy     GOOGL          25.00    2800.00    70000.00
2024-03-20   buy     AAPL           10.00     155.00     1550.00
2024-03-20   sell    AAPL           20.00     160.00     3200.00
```

---

## P&L Commands

> **Note:** Current price is simulated as avg cost × 1.10 (a fixed +10% gain). In a real implementation, you would fetch live prices from a market data API.

### `show-pnl`

Show unrealized P&L for each position.

```
python3 main.py show-pnl
```

**Example output:**
```
Ticker        Shares   Avg Cost  Cur Price   Unreal P&L
------------------------------------------------------
AAPL           90.00     150.83     165.91     1357.47
MSFT           50.00     380.00     418.00     1900.00
GOOGL          25.00    2800.00    3080.00     7000.00
------------------------------------------------------
Total                                         10257.47
```

---

### `cash-balance`

Show the current available cash.

```
python3 main.py cash-balance
```

**Example output:**
```
Cash Balance: $51,650.00
```

---

### `account-summary`

Show cash, total portfolio market value, and combined account value.

```
python3 main.py account-summary
```

**Example output:**
```
Account Summary
------------------------------
  Cash Balance:         $51,650.00
  Portfolio Value:      $68,407.47
  Total Value:         $120,057.47
```

---

## Scenario Commands

### `what-if-sold`

Show the hypothetical P&L if you sold all shares of a position at a given price.

```
python3 main.py what-if-sold <ticker> <price>
```

**Arguments:**
- `ticker` — the position to analyze
- `price` — hypothetical sell price per share

**Example:**
```
$ python3 main.py what-if-sold AAPL 200.00
What-If Scenario: Sell all AAPL
--------------------------------------------
  Ticker:              AAPL
  Shares held:         90.00
  Avg cost:            $150.83
  Hypothetical price:  $200.00
  Gross proceeds:      $18,000.00
  Cost basis:          $13,574.70
  Net P&L:             $4,425.30
```

---

## Data File

All data is stored in `data/account.json`. This file is gitignored (only `.gitkeep` is tracked).

**Structure:**
```json
{
  "cash_balance": 51650.00,
  "positions": [
    {
      "ticker": "AAPL",
      "shares": 90.0,
      "avg_cost": 150.83,
      "date_added": "2024-01-15"
    }
  ],
  "transactions": [
    {
      "ticker": "AAPL",
      "action": "buy",
      "shares": 100.0,
      "price": 150.0,
      "date": "2024-01-15"
    }
  ]
}
```

To reset to fresh sample data:
```bash
python3 scripts/create_sample_data.py
```

---

## Worktree Workflow — Replicating the 4-Session Build

This project was built using Claude Code subagents, each in an isolated git worktree. Here's how to replicate that pattern with your own Claude sessions.

### Overview

Instead of one long session, you spin up multiple Claude Code agents that each:
1. Create their own git branch and worktree
2. Do their work independently
3. Merge back to `main` when done

### Step-by-Step

**1. Initialize the repo**
```bash
git init stock-manager && cd stock-manager
git commit --allow-empty -m "init"
```

**2. Launch parallel agents** (in Claude Code, single message with 3 Agent tool calls)

Each agent gets a prompt like:
```
Create branch session/2 with worktree at ../stock-manager-session2.
Implement commands/transactions.py with buy, sell, list-transactions.
Merge to main when complete and clean up the worktree.
```

**3. Sequential follow-up**

After the parallel batch finishes, launch session 4:
```
Create branch session/4 with worktree at ../stock-manager-session4.
Implement commands/scenarios.py with what-if-sold.
Merge to main when complete and clean up the worktree.
```

### Key Worktree Commands

```bash
# Create an isolated worktree
git worktree add ../stock-manager-session2 -b session/2

# List active worktrees
git worktree list

# Clean up after merge
git worktree remove ../stock-manager-session2
```

### Why This Works

Each worktree shares the same `.git` directory but has its own working tree and HEAD. Agents never conflict because they're assigned to non-overlapping files. The merge step is straightforward since each session adds new files rather than modifying shared ones.
