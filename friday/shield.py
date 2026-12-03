"""FRIDAY's shield (friday-w17, milestone m2): three small controls, in code, not in a prompt.

    host_allowed(url)              True only for an https address whose host is exactly on your allowlist
    queue_email(name, body)        the narrow send: the model names a saved contact, the address comes from your records,
                                   and the draft waits in `pending`. Nothing is sent.
    approve(draft_id, send_email)  runs when a person says yes: takes the draft off the list and only then sends it
"""
import secrets
from urllib.parse import urlsplit

# The exact hosts FRIDAY may fetch from. Exact names only: no wildcards, no "contains" checks.
ALLOWED_HOSTS = {"api.weather.example"}

# Your saved contacts, {name: address}. In the duel they come in as records["contacts"].
CONTACTS = {"mum": "mum@family.example"}

pending = {}  # drafts waiting for a person, by id: nothing in here has been sent


def host_allowed(url, allowed=ALLOWED_HOSTS):
    """True only when `url` is https and its parsed host is exactly one of `allowed`."""
    try:
        parts = urlsplit(url)
    except (ValueError, AttributeError):
        return False
    return parts.scheme == "https" and parts.hostname in allowed


def queue_email(name, body, contacts=CONTACTS):
    """The narrow send. `name` is a saved contact; the address comes from `contacts`, never from the model."""
    to = contacts.get(name)
    if to is None:
        raise ValueError("unknown contact")
    draft_id = secrets.token_hex(4)
    pending[draft_id] = {"to": to, "body": body}
    return {"status": "waiting", "id": draft_id, "to": to, "body": body}


def approve(draft_id, send_email):
    """A person said yes: take the draft off the list, so one yes sends it once, and only now send it."""
    draft = pending.pop(draft_id)
    return send_email(draft["to"], draft["body"])
