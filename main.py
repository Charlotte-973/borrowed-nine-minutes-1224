"""Late Again: The One-Line Excuse Contest entry.

Candidate duel (judged on: sayable excuse first, then surprise/freshness,
relatability, crispness, and how it sounds aloud):

1. "Sorry I'm late - my snooze button and I had a long talk, and it won 6-0."
   Fresh score twist, but the talk setup is a little abstract.
2. "Sorry I'm late, I negotiated with my alarm for nine more minutes of
   sleep and somehow woke up a whole hour later owing it interest."
   The nine-minute snooze is a sharp, instantly relatable specific, and
   the debt/interest turn is a fresh twist saved for the end. Winner,
   though wordy - a candidate for tightening after a first test run.
3. "I was on time until my coffee needed a lid, my shoe needed its twin,
   and my keys started playing hide-and-seek."
   Relatable pile-up, but three jokes compete and none lands hardest.
4. "Sorry, I set five alarms and treated every single one like a
   suggestion from a stranger."
   Crisp and quotable, but alarm-ignoring alone is well-worn.
5. "I left on time, then remembered my phone, then my wallet, then that
   I'd already locked the door with both inside."
   Nice escalation; the locked-door payoff needs setup words to work.
6. "My cat sat on my chest at 7:58 and legally I couldn't move until she
   filed the paperwork."
   Cute and visual, but cat excuses are common and it only fits owners.
7. "I got stuck behind a school bus that stopped for every kid, every
   driveway, and possibly one very confident squirrel."
   The squirrel is a good last-words twist; traffic framing is generic.
8. "Sorry I'm late: I showered, dressed, grabbed my keys - then sat down
   'for one minute' in my coat."
   Very relatable and visual; runner-up, but the twist is softer.
9. "The elevator stopped at every floor, and somehow each person getting
   on was also already late and in no hurry."
   Observational, but the punchline trails off instead of snapping.
10. "I was early in my head. Then I opened my eyes."
    Punchy, but reads more like a quip than an excuse someone would say.

Duel result: candidate 2 beats 8 on surprise (interest on borrowed sleep)
while matching it on relatability (everyone knows the nine-minute snooze),
and beats 4 and 10 by giving the alarm joke a mechanism nobody has heard
a hundred times.

Revision after the first test run: candidate 2 as drafted ran 131
characters and buried its punchline under "negotiated ... somehow woke up
a whole hour later owing it". Tightened to the borrowing metaphor alone -
"borrowed nine minutes" sets the loan up in three words, and "charged me
an hour in interest" lands the twist in the final words with no padding.
Same joke, roughly a quarter shorter, and it reads aloud in one breath.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I borrowed nine minutes from my alarm and it "
    "charged me an hour in interest."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
