from pydantic import BaseModel, Field
from typing import Literal

# IncomingEmail: one customer email.
class IncomingEmail(BaseModel):
    id: str = Field (min_length = 1)
    sender: str = Field (min_length = 1)
    subject: str = Field (min_length = 1)
    body: str = Field (min_length = 1)

# 2. Ticket: what the LLM must produce.
class Ticket(BaseModel):
    category:Literal["billing", "delivery", "product_quality", "other"] =Field(description="exactly one of billing, delivery, product_quality, other")
    urgency: int = Field(ge=1,le=5, description="1 = no time pressure ... 5 = critical, e.g. a legal threat or an event tomorrow)")
    order_id: str|None = Field(pattern=r"^ORD-[0-9]+$", description="order number mentioned in the email (e.g. ORD-10234), and to leave it empty if none is mentioned",default=None)
    summary: str =Field(min_length=1,max_length=120, description="one sentence that an agent can read at glance")

# TicketResult: the record saved for each processed email.
class TicketResult(BaseModel):
    email_id: str = Field(description="row number of the email id as stored in database")
    ticket: Ticket|None = Field(description="the overall ticket object",default = None)
    action: str|None = Field(description="was any action taken against the email?",default = None)
    error_msg: str|None = Field(description="were there any error while processing the email?",default = None)



# ticket = Ticket(category = "category",urgency= 4,order_id="ORD-1232",summary="")