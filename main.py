"""72-Hour Zero-Capital $500 Playbook.

Writes a tight, hour-by-hour playbook to $MAKEFUN_OUTPUT_DIR/entry.txt:
a solo developer with $0 upfront capital and an AI coding assistant earns
a first $500 in 72 hours selling five pre-priced micro-fixes, paid on
completion. Every step names the platform, the buyer and their pain point,
the deliverable, the price, and the exact outreach message. Prices sum to
exactly $500. Stdlib only, deterministic, no network, no clock, no random.
"""

import os
import stat

PLAYBOOK = """72H $500 FIX SPRINT \u2014 $0 upfront, paid on delivery.
H0-3 UPWORK: Shopify owner; pain: discount code breaks at checkout. Fix + test video. $80. Msg: "Your code fails at checkout \u2014 fixed today for $80, pay only when it works."
H4-12 FIVERR: Etsy seller; pain: titles bury listings. 20 SEO titles rewritten. $60. Msg: "Your listings rank page 3 \u2014 20 titles rewritten for $60, pay on delivery."
H13-24 CONTRA: SaaS founder; pain: trial users never activate. 5-email onboarding sequence. $120. Msg: "Trials stall at signup \u2014 5-email activation sequence for $120, pay when activation rises."
H25-48 X DMs: indie hacker; pain: landing page converts under 1%. Hero + CTA rewrite. $140. Msg: "Your hero buries the benefit \u2014 rewritten for $140, pay only if signups rise in 7 days."
H49-72 GUMROAD: course creator; pain: checkout drops buyers. Checkout fix + copy. $100. Msg: "Your checkout leaks buyers \u2014 fixed for $100, pay on completion."
$500 = 80+60+120+140+100. No work before a yes + price in writing."""

PRICES = (80, 60, 120, 140, 100)


def main():
    assert sum(PRICES) == 500, "prices must total exactly $500"
    assert 1 <= len(PLAYBOOK) <= 1000, "playbook must be 1-1000 characters"
    assert PLAYBOOK.strip(), "playbook must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PLAYBOOK)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Round-trip check: what landed on disk must be exactly the playbook.
    with open(path, "r", encoding="utf-8") as fh:
        assert fh.read() == PLAYBOOK, "entry.txt round-trip mismatch"
    print("wrote %s (%d chars)" % (path, len(PLAYBOOK)))


if __name__ == "__main__":
    main()
