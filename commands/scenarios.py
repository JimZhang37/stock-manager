from storage import load_account


def what_if_sold(args):
    """Show hypothetical P&L if all shares of a ticker were sold at a given price."""
    account = load_account()
    ticker = args.ticker.upper()
    sell_price = args.price

    # Find the position
    position = None
    for pos in account.positions:
        if pos.ticker == ticker:
            position = pos
            break

    if position is None:
        print(f"No position found for {ticker}.")
        return

    shares = position.shares
    avg_cost = position.avg_cost
    gross_proceeds = shares * sell_price
    cost_basis = shares * avg_cost
    net_pnl = gross_proceeds - cost_basis

    print(f"What-If Scenario: Sell all {ticker}")
    print("-" * 44)
    print(f"  Ticker:              {ticker}")
    print(f"  Shares held:         {shares:.2f}")
    print(f"  Avg cost:            ${avg_cost:.2f}")
    print(f"  Hypothetical price:  ${sell_price:.2f}")
    print(f"  Gross proceeds:      ${gross_proceeds:,.2f}")
    print(f"  Cost basis:          ${cost_basis:,.2f}")
    print(f"  Net P&L:             ${net_pnl:,.2f}")


def register_commands(subparsers):
    """Register scenario-related CLI commands."""
    # what-if-sold
    wis = subparsers.add_parser("what-if-sold", help="Show hypothetical P&L for selling a position")
    wis.add_argument("ticker", help="Stock ticker symbol")
    wis.add_argument("price", type=float, help="Hypothetical sell price per share")
    wis.set_defaults(func=what_if_sold)
