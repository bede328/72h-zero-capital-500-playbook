#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short, step-by-step playbook to /output/entry.txt.
Deterministic: no network, no clock, no randomness -- every run
prints the exact same bytes.
"""

import os

ENTRY = (
    "72H, $0 TO $500: sell one-page booking sites to dental clinics with no online booking. "
    "1) H0-4 BUILD: prompt your AI coding assistant: \"Build a one-page dental booking site: "
    "services, prices, WhatsApp button, map, mobile-first.\" Host the demo free on Netlify as "
    "\"Smile Dental\". Price: $250 per clinic, paid on go-live. "
    "2) H4-12 OUTREACH: Google Maps lists 40 dental clinics with no booking button. Email/DM each: "
    "\"Hi, I built a booking page for clinics like yours, demo: [link]. Yours for $250, live in 24h, "
    "pay only when live. Reply YES and I'll send a preview with your clinic's name.\" "
    "3) H12-48 DELIVER 1: first YES: clone demo, swap name, photos, hours; deploy on Netlify; "
    "then message: \"Your site is live: [link]. Pay $250 here: [Stripe link].\" "
    "4) H48-72 DELIVER 2: follow up every non-reply: \"Still open? One slot left this week: $250, "
    "live tomorrow, pay on go-live.\" Close a second clinic the same way. "
    "TOTAL: 2 x $250 = $500 in 72 hours. No blog, no audience, no job applications."
)


def main() -> None:
    # Gate the competition requires: UTF-8 text, 1-1000 characters,
    # not whitespace only. Fail loudly instead of writing bad output.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry is whitespace only"
    ENTRY.encode("utf-8")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
