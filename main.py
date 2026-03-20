#!/usr/bin/env python3
"""Stock Account Manager — CLI for managing a stock portfolio."""

import argparse
from commands.holdings import register_commands as register_holdings
from commands.transactions import register_commands as register_transactions
from commands.pnl import register_commands as register_pnl
from commands.scenarios import register_commands as register_scenarios


def main():
    parser = argparse.ArgumentParser(
        description="Stock Account Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Register command groups
    register_holdings(subparsers)
    register_transactions(subparsers)
    register_pnl(subparsers)
    register_scenarios(subparsers)

    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        return

    args.func(args)


if __name__ == "__main__":
    main()
