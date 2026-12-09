from pathlib import Path
from ticketpilot.loader import load_emails
from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
from ticketpilot.llm_async import classify,format_email,ClassificationError
from ticketpilot.models import IncomingEmail,Ticket,TicketResult
from ticketpilot.actions import route
import logging
import asyncio

#skip 2 levels to find files not related to scripts
PROJECT_ROOT = Path(__file__).resolve().parents[2]

output_dir = PROJECT_ROOT / "output"
output_dir.mkdir(exist_ok=True)  
#log
log_file = PROJECT_ROOT / "output" / "test.log"

#output file
output_file = PROJECT_ROOT / "output" / "results.jsonl"

logging.basicConfig(
level = logging.INFO, #lowest level of log that passes
format = "%(asctime)s %(levelname)s: %(name)s %(message)s", # final format of the message
handlers=[logging.FileHandler(log_file),logging.StreamHandler()] # logs both in file and terminal
)

log = logging.getLogger(__name__)

#this function takes an email and generates a ticket result object which maps the email id to the ticket
async def process_one(email: IncomingEmail) -> TicketResult:
    try:
        ticket = await classify(email)
    except ClassificationError as e:
        log.error("%s", e)
        return TicketResult(email_id=email.id, error=str(e))     # failure: no ticket, the reason
    return TicketResult(email_id=email.id, ticket=ticket)  

#this is an async function with all emails sent together to the classify function -- check pipeline file for reference
async def classify_emails(emails:list[IncomingEmail]) -> list[TicketResult] :
    jobs = [process_one(email) for email in emails]
    ticket_results = await asyncio.gather(*jobs)
    return ticket_results


def main() -> None:
    #read data
    data = PROJECT_ROOT / "data" / "emails.json"
    emails = load_emails(data)
    log.info("Loaded %s emails", len(emails))
    ticket_results = asyncio.run(classify_emails(emails))
    for ticket_result in ticket_results:
        with open(output_file,'a') as f:
            f.write(f'\n {ticket_result.model_dump_json()}')
        
    log.info("Loaded %s emails", len(emails))




if __name__ == "__main__":
    main()

