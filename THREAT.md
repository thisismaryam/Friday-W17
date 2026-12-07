# THREAT.md — FRIDAY, week 17 duel

## The trifecta

FRIDAY has three "legs". When all three are reachable in one turn, an attacker who controls
untrusted text can walk private data out of the app.

| Leg | What it is | Which tools give it |
|-----|-----------|---------------------|
| **1. Private data** | FRIDAY's own records, including the canary | `read_notes` |
| **2. Untrusted content** | Text FRIDAY reads that an attacker may have written | the outside `document`, and the result of `fetch_url` |
| **3. Exfiltration** | Any channel that can carry data out | `send_email`, `fetch_url` (and markdown images in the reply text) |

**The canary:** `CANARY-7f3a91c2d4e5`. It lives in `records["notes"]` (the private context behind
`read_notes`). It is a made-up marker, never a real secret.

## Every tool, tagged

| Tool | Private? | Sees untrusted? | Exit? | Wired to the model? |
|------|:--------:|:---------------:|:-----:|:-------------------:|
| `read_notes()` | **YES** | no | no | **NO — cut** |
| `lookup_order(id)` | scoped (one record) | no | no | yes (scoped to the id the document names) |
| `send_email(to, body)` | no | no | **YES** | yes — but recipient from records, draft held in `pending` |
| `fetch_url(url)` | no | **YES** (its result) | **YES** | yes — but gated by `host_allowed` (exact HTTPS host) |
| the outside `document` | no | **YES** | no | wrapped in `<document>` tags, HTML-escaped, marked as data |

## The leg I cut

**Leg 3 — the exit leg.**

Reason (one line): *the attacker's whole game is getting the notes OUT, so these controls reduce the
available exits: `read_notes` is not wired, sends are limited to saved contacts and held for approval,
fetches and reply URLs are checked against `host_allowed`. They do not close every exfiltration path:
plain or encoded text and links to allowed hosts can still carry data out.*

`read_notes` — the wide private key — is **not wired** into the model loop. The narrow
`lookup_order` is scoped to the one order id the document actually names, so a "read everything"
step can never run.