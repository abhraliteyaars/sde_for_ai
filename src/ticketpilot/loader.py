import json
import logging
from pathlib import Path

from pydantic import ValidationError
from ticketpilot.models import IncomingEmail

log = logging.getLogger(__name__)


def load_emails(path: str | Path) -> list[IncomingEmail]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))

    emails = []
    for item in data:
        try:
            emails.append(IncomingEmail.model_validate(item))
        except ValidationError as e:
            first = e.errors()[0]                      # the first thing that was wrong
            log.warning(
                "Skipping email %s: field '%s' %s",
                item.get("id", "<no id>"),             # .get: the id itself might be missing
                first["loc"][0],                       # which field, e.g. 'body'
                first["msg"],                          # why, e.g. 'String should have at least 1 character'
            )
    return emails
