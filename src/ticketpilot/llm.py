from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
from openai import OpenAI
import asyncio
from ticketpilot.models import IncomingEmail,Ticket

def format_email(email:IncomingEmail) -> str:
    email_text = f" From:{email.sender} \n" f"Subject:{email.subject} \n" f"{email.body}"
    return email_text

def llm_function(email:IncomingEmail) -> Ticket:
#create an open ai object
    client = OpenAI(api_key=OPENAI_API_KEY)
    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

    #tell the LLM what its supposed to do - fixed for all prompts
    SYSTEM_PROMPT = ('You are a support triage assistant. Read the customer email and create a ticket'
                'with: category(billing,delivery,product_quality,others),'
                'urgency(1-5),'
                'order-id(E.g: ORD-1234 or null if none) '
                'and a 50 word summary'
                    )
    #response to prompt
    resp = client.chat.completions.parse(
        model=MODEL,
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role": "user", "content": format_email(email)}
            ],
        timeout=TIMEOUT_SECONDS,
        response_format=Ticket
    )

    message = resp.choices[0].message
    if message.refusal:
        raise ValueError(f"Model refused: {message.refusal}")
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
    ticket = llm_function(email)
    print(ticket.category, "\n")
    print(ticket.urgency, "\n")
    print(ticket.order_id, "\n")
    print(ticket.summary, "\n")