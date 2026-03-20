import json
from pathlib import Path
from models import Account

DATA_FILE = Path(__file__).parent / "data" / "account.json"


def load_account() -> Account:
    """Load account from JSON file, or return a default account."""
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            return Account.from_dict(json.load(f))
    return Account()


def save_account(account: Account) -> None:
    """Save account to JSON file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(account.to_dict(), f, indent=2)
