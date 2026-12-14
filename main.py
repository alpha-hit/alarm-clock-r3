#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Final round (R3) polish. Round 2 ranked 52/6351 (score 679420)
with the alarm surrendering to a hostage negotiation at exact
nine-minute ring intervals, ending on a three-beat punchline.
This final entry must replace that strong line, so it keeps the
negotiator character, the specific ring times, and the triple
beat, but escalates differently: the owner now bribes the clock,
and the clock's surrender is to play dead.

WIN METHOD - three original candidates drafted in-session:

A. "I rang at 7:00, 7:09, and 7:18; you offered me weekends,
   holidays, and your dignity, so at 7:27 I took the dignity
   and let you keep the bed."
   Rejected: the dignity grab is a clean twist, but weekends
   and holidays are abstract calendar words, nothing in the
   bribe is alarm-clock-specific, and "keep the bed" lands
   soft after "took the dignity".

B. "At 7:00 I rang, at 7:09 you negotiated, at 7:18 you cried,
   so at 7:27 I signed the ceasefire: no gym, no inbox, no
   pants."
   Rejected: tightest of the three and the ceasefire frame is
   fresh, but it reuses round 2's closing word "pants", the
   crying owner is a stock beat, and gym/inbox are generic
   morning dread rather than things a clock would want.

C. "I rang at 7:00, 7:09, and 7:18; you, a hostage negotiator
   in pajamas, offered weekends off, fresh batteries, and no
   sock drawer, so at 7:27 I played dead."
   CHOSEN: it keeps every element that scored in round 2 -
   four exact times at nine-minute intervals, the hostage-
   negotiator character, a three-beat list - then freshens
   each one. The negotiator gets a visual (pajamas), the
   triple becomes a bribe only an alarm clock could want
   (weekends off, fresh batteries, escape from the sock
   drawer where thrown clocks end up), and the surrender
   twist changes from accepting terms to playing dead, which
   is both the excuse and the punchline in three words.
"""

import hashlib
import os
import sys

# The negotiation, beat by beat: three rings, the pajama
# negotiator, the three-part bribe, the surrender at 7:27.
RINGS = ("7:00", "7:09", "7:18")
SURRENDER = "7:27"
BRIBE = ("weekends off", "fresh batteries", "no sock drawer")

LINE = (
    "I rang at 7:00, 7:09, and 7:18; you, a hostage negotiator "
    "in pajamas, offered weekends off, fresh batteries, and no "
    "sock drawer, so at 7:27 I played dead."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line, so any accidental edit
    # fails loudly instead of shipping quietly.
    if len(line) != 154 or len(line.split()) != 28:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "c69ff3de00cf55feea9d2a7b77df6225096fa6bd22eb3b5c9030678175f796b8":
        raise ValueError("pinned digest changed")
    beats = RINGS + ("hostage negotiator in pajamas",) + BRIBE + (
        SURRENDER, "I played dead")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    # The nine-minute intervals are the concrete detail; verify
    # the arithmetic instead of trusting the typed times.
    def minutes(clock):
        hours, mins = clock.split(":")
        return int(hours) * 60 + int(mins)

    stamps = [minutes(t) for t in RINGS + (SURRENDER,)]
    gaps = [b - a for a, b in zip(stamps, stamps[1:])]
    if gaps != [9, 9, 9]:
        raise ValueError("ring intervals must be nine minutes")
    lowered = line.lower()
    for stale in ("no witnesses", "no work", "no pants", "mercy",
                  "snooze", "threw me", "calendar", "dentist",
                  "five more minutes", "clocked out", "ceasefire",
                  "dignity"):
        if stale in lowered:
            raise ValueError("stale or rejected phrase: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    # Read back what the judge will read and verify it byte for
    # byte, so a truncated or mangled write cannot ship.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("entry.txt read-back mismatch")
    if written.decode("utf-8").strip() != LINE:
        raise ValueError("entry.txt content mismatch")
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.split())} words -> {path}")


if __name__ == "__main__":
    sys.exit(main())
