import os
from pathlib import Path

ENTRY = (
    "Your first $1,000 in seven days: sell missed-call rescue to plumbers and HVAC firms "
    "— owners on ladders miss $300–$800 emergency jobs. "
    "Your AI agent lists 150 firms on Google Maps, flags reviews saying 'never called back', "
    "writes each owner a message quoting it, and builds a demo answering with their hours "
    "and prices, texting back missed callers. "
    "Day 1: build demo, list 150. "
    "Days 2–3: send 75/day; assume 135 ignore you, 15 reply, 10 take a 10-minute demo, "
    "calling it themselves. "
    "Day 4: walk into the 10 nearest non-repliers, demo on your phone. "
    "Days 4–5: close 5 at $250 upfront by card link — lands same day, no marketplace hold. "
    "5 × $250 = $1,250 − ~3% fees ≈ $1,212. "
    "Days 6–7: agent installs each in 2 hours; a 6th demo covers a refund. "
    "Start $0: free agent tier, your phone. "
    "Under 5 replies by day 3? Same demo, dentists. "
    "Start now: list 20 plumbers with a 'never called back' review."
)

assert 1 <= len(ENTRY) <= 900, f"entry gate: {len(ENTRY)} chars"
assert ENTRY.strip(), "entry gate: text is only whitespace"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
target = out_dir / "entry.txt"
out_dir.mkdir(parents=True, exist_ok=True)
target.write_text(ENTRY, encoding="utf-8")
