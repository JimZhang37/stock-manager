from datetime import date
from models import Position
from storage import load_account, save_account


def add_position(args):
    """Add a new stock position to the account."""
    account = load_account()

    # Check if position already exists
    for pos in account.positions:
        if pos.ticker == args.ticker.upper():
            print(f"Position in {args.ticker.upper()} already exists. Use 'buy' to add shares.")
            return

    position = Position(
        ticker=args.ticker.upper(),
        shares=args.shares,
        avg_cost=args.price,
        date_added=date.today().isoformat(),
    )
    account.positions.append(position)
    save_account(account)
    print(f"Added position: {position.shares} shares of {position.ticker} @ ${position.avg_cost:.2f}")


def list_positions(args):
    """List all current positions."""
    account = load_account()

    if not account.positions:
        print("No positions found.")
        return

    print(f"{'Ticker':<8} {'Shares':>10} {'Avg Cost':>10} {'Date Added':>12}")
    print("-" * 44)
    for pos in account.positions:
        print(f"{pos.ticker:<8} {pos.shares:>10.2f} {pos.avg_cost:>10.2f} {pos.date_added:>12}")


def remove_position(args):
    """Remove a position from the account."""
    account = load_account()
    ticker = args.ticker.upper()

    original_count = len(account.positions)
    account.positions = [p for p in account.positions if p.ticker != ticker]

    if len(account.positions) == original_count:
        print(f"No position found for {ticker}.")
        return

    save_account(account)
    print(f"Removed position in {ticker}.")


def register_commands(subparsers):
    """Register holdings-related CLI commands."""
    # add-position
    add_pos = subparsers.add_parser("add-position", help="Add a new stock position")
    add_pos.add_argument("ticker", help="Stock ticker symbol")
    add_pos.add_argument("shares", type=float, help="Number of shares")
    add_pos.add_argument("price", type=float, help="Purchase price per share")
    add_pos.set_defaults(func=add_position)

    # list-positions
    list_pos = subparsers.add_parser("list-positions", help="List all positions")
    list_pos.set_defaults(func=list_positions)

    # remove-position
    rm_pos = subparsers.add_parser("remove-position", help="Remove a position")
    rm_pos.add_argument("ticker", help="Stock ticker symbol to remove")
    rm_pos.set_defaults(func=remove_position)
