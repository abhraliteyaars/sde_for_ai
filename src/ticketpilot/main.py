from pathlib import Path
from ticketpilot.loader import load_emails
from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
from ticketpilot.llm import classify,format_email,ClassificationError
from ticketpilot.models import IncomingEmail,Ticket
import logging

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

def classify_emails(emails:list[IncomingEmail]) -> list[Ticket] :
    tickets = []
    for email in emails:
        try:
            ticket = classify(email)
        except ClassificationError as e:
            log.error("%s", e)
            continue
        tickets.append(ticket)
    return tickets


def main() -> None:
    #read data
    data = PROJECT_ROOT / "data" / "emails.json"
    emails = load_emails(data)
    log.info("Loaded %s emails", len(emails))
    tickets = classify_emails(emails)
    for ticket in tickets:
        print(ticket.category, "\n")
        print(ticket.urgency, "\n")
        print(ticket.order_id, "\n")
        print(ticket.summary, "\n")
    log.info("Loaded %s emails", len(emails))

    


if __name__ == "__main__":
    main()

