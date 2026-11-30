from pathlib import Path

from ticketpilot.loader import load_emails
from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
import logging



def main() -> None:

    #skip 2 levels to find files not related to scripts
    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    output_dir = PROJECT_ROOT / "output"
    output_dir.mkdir(exist_ok=True)  

    #log
    log_file = PROJECT_ROOT / "output" / "test.log"

    logging.basicConfig(
    level = logging.INFO, #lowest level of log that passes
    format = "%(asctime)s %(levelname)s: %(name)s %(message)s", # final format of the message
    handlers=[logging.FileHandler(log_file),logging.StreamHandler()] # logs both in file and terminal
    )

    log = logging.getLogger(__name__)

    #read data
    data = PROJECT_ROOT / "data" / "emails.json"
    emails = load_emails(data)
    log.info("Loaded %s emails", len(emails))

if __name__ == "__main__":
    main()

