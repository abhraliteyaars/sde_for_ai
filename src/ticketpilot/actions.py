# billing → "Refund review drafted for ..."
# delivery → look up the order in a small fake dict of order statuses and report it (unknown order → say so)
# product_quality → "Quality report created for ..."
# other → "Forwarded to support team"
from ticketpilot.models import Ticket

order_status = {"ORD-10234":"Delivered","ORD-5531":"In-transit","ORD-10877":"Delivered","ORD-10999":"Returned"}

def billing(ticket:Ticket) -> str:
    return f"Refund review drafted for: {ticket.order_id} and {ticket.summary}"

def delivery(ticket:Ticket) -> str:
    ordernum = ticket.order_id
    if ordernum is not None:
        orderstatus = order_status.get(ordernum) ##returns None if order number not present
        return f"Order status for: {ordernum} is {orderstatus}"
    else:
        return f"No record of order  {ordernum} "
    

def product_quality(ticket:Ticket) -> str:
    return f"Quality report created for {ticket.order_id}"

def other(ticket:Ticket) -> str:
    return f"{ticket.order_id} forwarded to Support team"

#actions registry - what to do depending on category : function
ACTIONS ={
    "billing":billing,
    "delivery":delivery,
    "product_quality":product_quality,
    "other":other
}


def route(ticket:Ticket) ->str|None:
    category = ticket.category
    urgency = ticket.urgency
    action = ACTIONS[category]
    if urgency ==5:
        return "Escalated to call center"
    else:
        action_receipt = action(ticket)
        return action_receipt

if __name__ == "__main__":
    ticket =Ticket(category='delivery', urgency=5, order_id='ORD-10234', summary="Order of 200 branded mugs was due Monday, and the event is tomorrow.")
    print(route(ticket))
