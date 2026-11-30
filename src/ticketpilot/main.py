from pathlib import Path

from ticketpilot.loader import load_emails
from ticketpilot.config import config_settings


def main() -> None:
    file = Path(__file__).resolve().parents[2] / "data" / "emails.json"
    print(config_settings)


if __name__ == "__main__":
    main()

