from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
import openai
from openai import OpenAI
from ticketpilot.models import IncomingEmail,Ticket
from pydantic import ValidationError

#custom error class to capture all kinds of api errors from open ai
class ClassificationError(Exception):
    """Raised when an email could not be turned into a valid Ticket."""

#create an open ai object
client = OpenAI(api_key=OPENAI_API_KEY,max_retries=5)

#tell the LLM what its supposed to do - fixed for all prompts
SYSTEM_PROMPT = ('You are a support triage assistant. Read the customer email and create a ticket '
            'with: category(billing,delivery,product_quality,other),'
            'urgency(1-5),'
            'order-id(E.g: ORD-1234 or null if none) '
            'and a one sentence 120 character summary'
                )

#helper function to transform the email into a string
def format_email(email:IncomingEmail) -> str:
    email_text = f" From:{email.sender} \n" f"Subject:{email.subject} \n" f"{email.body}"
    return email_text

def classify(email:IncomingEmail) -> Ticket|None:
    #response to prompt
    try:
        resp = client.chat.completions.parse(
            model=MODEL,
            messages=[
                {"role":"system","content":SYSTEM_PROMPT},
                {"role": "user", "content": format_email(email)}
                ],
            timeout=TIMEOUT_SECONDS,
            response_format=Ticket
        )
    except (openai.APIError, ValidationError) as e:        # any API failure, or a reply that doesn't fit Ticket
        raise ClassificationError(f"Email {email.id}: {type(e).__name__}: {e}") from e
    
    message = resp.choices[0].message
    if message.refusal:
        raise ClassificationError(f"Model refused: {message.refusal}")
    # return text
    return message.parsed




# messages=[{"role": "user", "content": email}]
# print(messages)
if __name__ == "__main__":
    email =  IncomingEmail.model_validate(
     {
    "id": "E4",
    "sender": "sam@agency.co",
    "subject": "Catalogue request",
    "body": "Can you send your 2027 corporate gifting catalogue?"
  }
    )
    ticket = classify(email)
    # print(ticket.category, "\n")
    # print(ticket.urgency, "\n")
    # print(ticket.order_id, "\n")
    # print(ticket.summary, "\n")