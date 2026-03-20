from storage import load_account


def show_pnl(args):
    """Show unrealized P&L for each position."""
    account = load_account()

    if not account.positions:
        print("No positions found.")
        return

    print(f"{'Ticker':<8} {'Shares':>10} {'Avg Cost':>10} {'Cur Price':>10} {'Unreal P&L':>12}")
    print("-" * 54)
    total_pnl = 0.0
    for pos in account.positions:
        current_price = pos.avg_cost * 1.1  # simulated +10%
        unrealized = (current_price - pos.avg_cost) * pos.shares
        total_pnl += unrealized
        print(f"{pos.ticker:<8} {pos.shares:>10.2f} {pos.avg_cost:>10.2f} {current_price:>10.2f} {unrealized:>12.2f}")
    print("-" * 54)
    print(f"{'Total':<8} {'':>10} {'':>10} {'':>10} {total_pnl:>12.2f}")


def cash_balance(args):
    """Show current cash balance."""
    account = load_account()
    print(f"Cash Balance: ${account.cash_balance:,.2f}")


def account_summary(args):
    """Show account summary: cash, portfolio value, and total account value."""
    account = load_account()

    portfolio_value = 0.0
    for pos in account.positions:
        current_price = pos.avg_cost * 1.1  # simulated +10%
        portfolio_value += pos.shares * current_price

    total_value = account.cash_balance + portfolio_value

    print("Account Summary")
    print("-" * 30)
    print(f"  Cash Balance:     ${account.cash_balance:>12,.2f}")
    print(f"  Portfolio Value:  ${portfolio_value:>12,.2f}")
    print(f"  Total Value:      ${total_value:>12,.2f}")


def register_commands(subparsers):
    """Register P&L-related CLI commands."""
    # show-pnl
    pnl = subparsers.add_parser("show-pnl", help="Show unrealized P&L for all positions")
    pnl.set_defaults(func=show_pnl)

    # cash-balance
    cash = subparsers.add_parser("cash-balance", help="Show current cash balance")
    cash.set_defaults(func=cash_balance)

    # account-summary
    summary = subparsers.add_parser("account-summary", help="Show account summary")
    summary.set_defaults(func=account_summary)
