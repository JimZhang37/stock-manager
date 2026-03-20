from datetime import date
from models import Position, Transaction
from storage import load_account, save_account


def buy(args):
    """Buy shares of a stock ticker."""
    account = load_account()
    ticker = args.ticker.upper()
    shares = args.shares
    price = args.price
    total_cost = shares * price

    if total_cost > account.cash_balance:
        print(f"Insufficient cash. Need ${total_cost:,.2f} but only have ${account.cash_balance:,.2f}.")
        return

    # Update or create position
    existing = None
    for pos in account.positions:
        if pos.ticker == ticker:
            existing = pos
            break

    if existing:
        # Update avg_cost and shares
        total_value = (existing.shares * existing.avg_cost) + total_cost
        existing.shares += shares
        existing.avg_cost = total_value / existing.shares
    else:
        account.positions.append(Position(
            ticker=ticker,
            shares=shares,
            avg_cost=price,
            date_added=date.today().isoformat(),
        ))

    # Deduct cash and record transaction
    account.cash_balance -= total_cost
    account.transactions.append(Transaction(
        ticker=ticker,
        action="buy",
        shares=shares,
        price=price,
        date=date.today().isoformat(),
    ))

    save_account(account)
    print(f"Bought {shares:.2f} shares of {ticker} @ ${price:.2f} (total: ${total_cost:,.2f})")
    print(f"Cash balance: ${account.cash_balance:,.2f}")


def sell(args):
    """Sell shares of a stock ticker."""
    account = load_account()
    ticker = args.ticker.upper()
    shares = args.shares
    price = args.price

    # Find position
    existing = None
    for pos in account.positions:
        if pos.ticker == ticker:
            existing = pos
            break

    if existing is None:
        print(f"No position found for {ticker}.")
        return

    if shares > existing.shares:
        print(f"Cannot sell {shares:.2f} shares. Only holding {existing.shares:.2f} shares of {ticker}.")
        return

    total_proceeds = shares * price

    # Update position
    existing.shares -= shares
    if existing.shares == 0:
        account.positions = [p for p in account.positions if p.ticker != ticker]

    # Add cash and record transaction
    account.cash_balance += total_proceeds
    account.transactions.append(Transaction(
        ticker=ticker,
        action="sell",
        shares=shares,
        price=price,
        date=date.today().isoformat(),
    ))

    save_account(account)
    print(f"Sold {shares:.2f} shares of {ticker} @ ${price:.2f} (total: ${total_proceeds:,.2f})")
    print(f"Cash balance: ${account.cash_balance:,.2f}")


def list_transactions(args):
    """List all transactions."""
    account = load_account()

    if not account.transactions:
        print("No transactions found.")
        return

    print(f"{'Date':<12} {'Action':<6} {'Ticker':<8} {'Shares':>10} {'Price':>10} {'Total':>12}")
    print("-" * 62)
    for t in account.transactions:
        print(f"{t.date:<12} {t.action:<6} {t.ticker:<8} {t.shares:>10.2f} {t.price:>10.2f} {t.total:>12.2f}")


def register_commands(subparsers):
    """Register transaction-related CLI commands."""
    # buy
    buy_cmd = subparsers.add_parser("buy", help="Buy shares of a stock")
    buy_cmd.add_argument("ticker", help="Stock ticker symbol")
    buy_cmd.add_argument("shares", type=float, help="Number of shares to buy")
    buy_cmd.add_argument("price", type=float, help="Price per share")
    buy_cmd.set_defaults(func=buy)

    # sell
    sell_cmd = subparsers.add_parser("sell", help="Sell shares of a stock")
    sell_cmd.add_argument("ticker", help="Stock ticker symbol")
    sell_cmd.add_argument("shares", type=float, help="Number of shares to sell")
    sell_cmd.add_argument("price", type=float, help="Price per share")
    sell_cmd.set_defaults(func=sell)

    # list-transactions
    list_txn = subparsers.add_parser("list-transactions", help="List all transactions")
    list_txn.set_defaults(func=list_transactions)
