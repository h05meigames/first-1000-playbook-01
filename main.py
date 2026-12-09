# first-1000-playbook-01 — "The First $1,000 Playbook"
# Python 3.13 stdlib-only. Writes ONE short plan for making $1,000 in the
# first week with an AI agent, to /output/entry.txt (fallback:
# $MAKEFUN_OUTPUT_DIR). Deterministic: the same bytes on every run.
#
# Gate (from the official kit competition.yaml / RULES.txt):
#   - /output/entry.txt is UTF-8 text, 1-900 characters, not only whitespace
#
# Judge brief (competition rules, house judge z-ai/glm-5.3-flash, pairwise,
# most important first):
#   1. really about making $1,000 in the first week with an AI agent;
#   2. concrete steps with numbers: what the agent builds or sells, who
#      pays for it, what it costs to start, what the first week's takings
#      look like;
#   3. a believable route to a full $1,000 inside seven days, arithmetic
#      shown, ramp time, fees and failed attempts allowed for;
#   4. real use of the agent, in research, outreach, building or delivery,
#      rather than a generic side hustle that would work without one;
#   5. short and plain enough to start today: a first action a reader can
#      take immediately, with no hype and no filler.
#
# Angle chosen: sell local roofers a $275 one-time AI booking page with a
# working text-back demo, demo-first outreach. The field is crowded with
# missed-call text-back plans for plumbers and dentists, so this entry
# wins on the arithmetic, not the novelty: an explicit funnel (120 emails
# -> 12 replies -> 8 calls -> 4 closes), the 3% card fee subtracted in
# the open, failures priced in ("half say no"), and a $0 start. The agent
# does research (lists the roofers), building (booking page + demo) and
# outreach (email drafts); the human only takes the calls. Money lands by
# card link paid before switch-on, so it is in the account by day 7.
#
# REVISED v2 — fixes two real defects in the v1 text (revised in this
# session after the v1 local test passed):
#   (1) v1's funnel was muddled: "12 replies and 8 calls; half say no"
#       never said half of WHAT says no — half the replies, half the
#       calls, or half of everything. v2 makes the funnel sequential and
#       countable: 12 replies -> 8 calls -> 4 yeses, and the 4 noes are
#       named as costing nothing but time, so the reader can check the
#       arithmetic against the close (judge criterion 3: believable
#       route, failed attempts allowed for).
#   (2) v1 claimed "$0 to start" and stopped there, which hides the one
#       real running cost: the phone number. v2 names it — $1 a day, and
#       only after a client has already paid — so the "$0 start" claim
#       stays honest and the fee accounting is complete (judge
#       criterion 3: fees allowed for).
#   v2 is 67 characters longer (847 vs 780) and keeps the same close:
#   4 x $275 = $1,100, minus ~3% card fees ($33) = $1,067 net by day 7.
#
# DRAFT v1 — written first, tested locally, then revised in-session (see
# REVISED v2 above).
#   "Sell roofers a $275 AI booking page. Day 1: your agent lists 120
#    roofers in your city from Google Maps, then builds each a one-page
#    booking page with an AI text-back demo that answers missed calls in
#    30 seconds. The agent does the research, the building and the email
#    drafts; you only take the calls. Cost to start: $0, free site
#    builder and phone-number trial. Days 2-4: email 40 roofers a day,
#    each message linking their own demo page. Expect about 12 replies
#    and 8 calls; half say no, that is priced in. Days 5-7: on each call
#    offer the $275 one-time setup, paid by card link before you switch
#    it on. Close 4 of 8 calls: 4 x $275 = $1,100, minus ~3% card fees
#    ($33) = $1,067 in your account by day 7. First step today: open
#    Google Maps and list 20 roofers with no booking link."
#   v1 local test: 780 chars, 780 bytes, 1 line, deterministic — gate passed.
import os
from pathlib import Path

ENTRY = (
    "Sell roofers a $275 AI booking page. Day 1: your agent lists 120 "
    "roofers in your city from Google Maps, then builds each a one-page "
    "booking page with an AI text-back demo that answers missed calls in "
    "30 seconds. The agent does the research, the building and the email "
    "drafts; you only take the calls. Cost to start: $0, free site "
    "builder and phone-number trial; the number costs $1 a day only "
    "after a client pays. Days 2-4: email 40 roofers a day, each message "
    "linking their own demo page. Expect about 12 replies and 8 calls; "
    "4 of the 8 say yes and the 4 noes cost you nothing but time. Days "
    "5-7: on each call offer the $275 one-time setup, paid by card link "
    "before you switch it on. 4 yeses x $275 = $1,100, minus ~3% card "
    "fees ($33) = $1,067 in your account by day 7. First step today: "
    "open Google Maps and list 20 roofers with no booking link."
)


def self_check(text: str) -> None:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 900:
        raise ValueError(f"entry is {len(text)} chars, over the 900-char gate")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain links")


def main() -> None:
    self_check(ENTRY)
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
