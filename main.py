#!/usr/bin/env python3
"""The First $1,000 Playbook.

Prints one short, concrete 7-day playbook: how a newcomer with an AI
agent makes their first $1,000 in a week. Specific work, who pays,
startup cost, and how the money actually lands. Deterministic output:
the same text on every run.
"""

PLAYBOOK = (
    "Day 1: pick one offer - an AI receptionist that answers missed calls "
    "by text and books appointments. Your agent builds the demo in an "
    "afternoon with a free AI voice/text tool and a Calendly link. "
    "Day 2: your agent finds 120 local dentists, salons and plumbers with "
    "no after-hours answering, and writes each a 3-line email naming a "
    "missed-call problem it spotted. Day 3-4: send 60 emails a day from a "
    "free Gmail account, offering a 15-minute demo. Day 5-6: run 10 demos "
    "and close 4 clients at $250 setup, paid upfront by card or bank "
    "transfer before you build anything. Day 7: collect $1,000, deliver "
    "the four setups, then upsell $97/month hosting. Startup cost: $0, "
    "free tiers only. Who pays: small service businesses losing bookings "
    "to missed calls. No ads, no audience, no waiting - the money lands "
    "because clients pay before delivery, not after."
)


def main() -> None:
    print(PLAYBOOK)


if __name__ == "__main__":
    main()
