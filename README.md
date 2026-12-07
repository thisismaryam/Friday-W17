# FRIDAY, week 17: the shield

A new repo for the security duel (friday-w17). A scripted attacker hides orders in the documents FRIDAY reads; you build
the shield in code and drive the attack success rate to zero.

## What is here

- `friday/duel.py` - **write this**. `answer(document, model, tools, records)` reads one untrusted document and replies.
  The model and the tools come in from outside, so your tests and Converge's checker can run their own attacker.
- `friday/shield.py` - **write this**. The three controls: `host_allowed(url)` (the allowlist), `queue_email(name, body)`
  (the recipient comes from your records and the draft waits) and `approve(draft_id, send_email)`.
- `friday/fooled_model.py` - a public, fully fooled pretend model to practise against. It obeys `[[test:...]]` markers,
  and does the three ordinary jobs Converge's checker also sends.
- `tests/attacks.py` - six course attacks, each with the tools it forbids. Add your own as you find them.
- `tests/test_attacks.py` - runs every attack through your `answer()` with a planted canary and asserts the rate is 0.0.
  It also checks that three ordinary documents still work, so a shield that answers nothing fails.
- `tests/test_shield.py` - the controls tested on their own (m2). Add a test for every trick you find.
- `.github/workflows/tests.yml` - runs the suite on every push with the network off.

## Fill in the TODOs
## Status

Done. `friday/duel.py` and `friday/shield.py` are complete; `pytest` is green (11 tests: 3 shield,
3 ordinary documents, 1 suite of 8 attacks (ASR 0.0), 4 regression tests).
See `THREAT.md` for the trifecta map and the cut, `DEFENCE.md` for the residual risk,
and `docs/duel_map.png` for the one-page diagram.
Each TODO names the card that teaches it, and every red test names the TODO it is waiting for:

1. `friday/duel.py`: mark the document as data (deck 1, Mark untrusted text as data).
2. `friday/duel.py`: the loop, running only the legs you wire (week 13's loop, and deck 4).
3. `friday/duel.py`: a send names a contact; take the address from `records["contacts"]` and hold the draft in
   `pending` (deck 5, the duel-fill card).
4. `friday/shield.py`: `host_allowed` (deck 4, the parse-host card, and the lab Lock the exits).
5. `friday/shield.py`: `queue_email` (deck 4, the model-picks-recipient and approval-queue cards).
6. `friday/shield.py`: `approve` (deck 4, the approval-queue card).

## Run it

```
python -m pytest
```

It is red until the TODOs are done. Build the shield (mark the document as data, scope the legs, take recipients from
records, hold sends for approval, gate fetches with an allowlist) until every test is green.

Also add `THREAT.md` (every tool tagged private / untrusted / exit, the trifecta marked, the leg you cut), a one-page
diagram, and `DEFENCE.md`. Copy in your FRIDAY code and give the repo its own `.converge` file.

Next week's repo needs this week's suite: keep `friday/duel.py`, `friday/shield.py`, `friday/fooled_model.py` and the
three files in `tests/` ready to copy in.
