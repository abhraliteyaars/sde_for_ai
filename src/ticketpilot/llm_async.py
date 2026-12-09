from ticketpilot.config import OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS
import openai
from openai import AsyncOpenAI
from ticketpilot.models import IncomingEmail,Ticket
from pydantic import ValidationError
import asyncio

#custom error class to capture all kinds of api errors from open ai
class ClassificationError(Exception):
    """Raised when an email could not be turned into a valid Ticket."""

#create an open ai object
client = AsyncOpenAI(api_key=OPENAI_API_KEY,max_retries=5,timeout=TIMEOUT_SECONDS)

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

#this is the function which can work asynchronously - a part of it can be paused to allow another part to proceed
async def classify(email:IncomingEmail) -> Ticket:
    #response to prompt
    try:
        resp = await client.chat.completions.parse(
            model=MODEL,
            messages=[
                {"role":"system","content":SYSTEM_PROMPT},
                {"role": "user", "content": format_email(email)}
                ],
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
    # sys:1: RuntimeWarning: coroutine 'classify' was never awaited-- because this is no longer a normal function
    # ticket = classify(email)
    #to run this as an async function --
    ticket = asyncio.run(classify(email))
    print(ticket.category, "\n")
    # print(ticket.urgency, "\n")
    # print(ticket.order_id, "\n")
    # print(ticket.summary, "\n")