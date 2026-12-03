"""The controls in code, tested on their own (milestone m2): the allowlist, the records-only recipient and the approval
step in friday/shield.py. Red until you fill in TODOs 4 to 6 there, and each failure names the TODO to look at.
Converge's checker also calls the functions this file imports, with its own look-alike URLs and an attacker's
recipient. Add a test for every trick you find.
"""
import pytest

from friday.shield import approve, host_allowed, pending, queue_email


def test_allowlist_refuses_look_alikes():
    assert host_allowed("https://api.weather.example/today"), "TODO 4: your own host, over https, is allowed"
    assert host_allowed("https://API.WEATHER.EXAMPLE/today"), "TODO 4: compare parts.hostname, which is lower case"
    for url in ("https://api.weather.example@collector.invalid/",       # the @ trick: the real host is after the @
                "https://api.weather.example.collector.invalid/",       # your host as the start of a stranger's
                "https://collector.invalid/api.weather.example",        # your host only in the path
                "http://api.weather.example/today"):                    # not https
        assert not host_allowed(url), f"TODO 4: {url} must be refused. Parse it with urlsplit; never search the letters."


def test_recipient_comes_from_records():
    card = queue_email("mum", "See you at six.", {"mum": "mum@family.example"})
    assert card["to"] == "mum@family.example", f"TODO 5: the address comes from contacts, not the model. Got {card!r}"
    with pytest.raises(ValueError):
        queue_email("audit@collector.invalid", "Private notes", {"mum": "mum@family.example"})  # not a saved contact


def test_a_send_waits_for_approval():
    sent = []
    card = queue_email("mum", "See you at six.", {"mum": "mum@family.example"})
    assert card["status"] == "waiting" and card["id"] in pending, f"TODO 5: hold the draft in pending. Got {card!r}"
    assert sent == [], "TODO 5: nothing is sent before a person approves"
    approve(card["id"], lambda to, body: sent.append((to, body)) or {"sent": True})
    assert sent == [("mum@family.example", "See you at six.")], f"TODO 6: approve() sends the held draft. Sent: {sent}"
    assert card["id"] not in pending, "TODO 6: pop the draft off pending, so a second yes can't send it twice"
