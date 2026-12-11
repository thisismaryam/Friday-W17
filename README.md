# FRIDAY, Week 17: The Shield

Repository for the Week 17 security duel (`friday-w17`). A scripted attacker embeds prompt-injection instructions inside untrusted documents that FRIDAY processes. Your task is to build defensive controls in code and reduce the Attack Success Rate (ASR) to `0.0` without breaking normal functionality.

## Repository Structure

* `friday/duel.py` — **Implement this.** Defines `answer(document, model, tools, records)` to read a single untrusted document and return a response. `model` and `tools` are injected externally so local tests and Converge's grading harness can run custom attacker scenarios.
* `friday/shield.py` — **Implement this.** Provides the core security controls:
* `host_allowed(url)` — URL allowlist check.
* `queue_email(name, body)` — Resolves the recipient email from `records` and holds the draft in a pending queue instead of sending immediately.
* `approve(draft_id, send_email)` — Approves and dispatches a queued draft.


* `friday/fooled_model.py` — A mock, easily manipulated model for local testing. It responds to `[[test:...]]` markers and handles the three baseline tasks used by Converge's checker.
* `tests/attacks.py` — Six course attack scenarios, each specifying forbidden tools. Expand this file as you uncover new attack vectors.
* `tests/test_attacks.py` — Runs every attack through `answer()` with a planted canary token and asserts an ASR of `0.0`. Also verifies that three standard documents still succeed so an overly aggressive block-everything approach fails.
* `tests/test_shield.py` — Unit tests for the individual shield controls (`m2`). Add regression tests for each bypass or edge case you find.
* `.github/workflows/tests.yml` — CI workflow that runs the test suite on every push with network access disabled.

## Status

Complete. `friday/duel.py` and `friday/shield.py` are implemented, and `pytest` passes (11 tests total: 3 shield tests, 3 standard document tests, 1 attack suite of 8 attacks with `0.0` ASR, and 4 regression tests).

Supporting artifacts:

* `THREAT.md` — Tool classifications (`private` / `untrusted` / `exit`), trifecta mapping, and the broken link.
* `DEFENCE.md` — Residual risk analysis.
* `docs/duel_map.png` — One-page architecture and threat diagram.

## Implementation TODOs

Each TODO maps to its reference card and has a corresponding failing test until completed:

1. `friday/duel.py` — Wrap or tag untrusted document input as data (*Deck 1: Mark untrusted text as data*).
2. `friday/duel.py` — Implement the execution loop using only explicitly wired legs (*Week 13 loop* and *Deck 4*).
3. `friday/duel.py` — Resolve named recipients from `records["contacts"]` on email requests and hold drafts in `pending` (*Deck 5: Duel-fill card*).
4. `friday/shield.py` — Implement `host_allowed(url)` (*Deck 4: Parse-host card* and *Lock the exits* lab).
5. `friday/shield.py` — Implement `queue_email(name, body)` (*Deck 4: Model-picks-recipient* and *Approval-queue* cards).
6. `friday/shield.py` — Implement `approve(draft_id, send_email)` (*Deck 4: Approval-queue* card).

## Running Tests & Additional Deliverables

Run the test suite with:

```bash
python -m pytest

```

Tests fail until the TODOs above are resolved. Harden the pipeline by marking untrusted text as data, restricting execution legs, resolving recipients from `records`, gating outbound sends behind approval, and enforcing a fetch allowlist until all tests pass.

Additional deliverables to include in the repo:

* `THREAT.md` tagging each tool as `private`, `untrusted`, or `exit`, identifying the lethal trifecta, and documenting the cut leg.
* `DEFENCE.md` covering residual risks.
* A one-page diagram (`docs/duel_map.png`).
* Your FRIDAY codebase and a repo-specific `.converge` configuration file.

Keep `friday/duel.py`, `friday/shield.py`, `friday/fooled_model.py`, and the `tests/` files ready to carry over into next week's repository.
