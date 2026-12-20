#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Draft candidates (original, judged for specificity, a human detail,
and one sharp final twist):

1. I remembered your birthday every day this week, just never on the actual day.
   -> Clean twist, but a little generic; no concrete scene.
2. I set 14 reminders, snoozed all 14, and now my phone thinks your birthday
   is a recurring meeting I keep declining.
   -> Specific and modern; slightly long, twist lands a beat late.
3. I bought you a cake, tested one slice for quality control, and woke up
   three days later covered in frosting and shame.
   -> Vivid and human, but the cake-eating excuse is a familiar family.
4. My dog ate your birthday card, so I spent the day teaching him to burp
   "Happy Birthday" -- he is still only at "Hap."
   -> Cute visual; dog-ate-it framing is well worn.
5. I remembered at 11:58 p.m. and spent the last two minutes of your
   birthday eating your cake so it would not go to waste.
   -> Selfish, funny, specific time; again cake-based.
6. I asked Siri to remind me, she said "okay," and apparently we both lied.
   -> Punchy, but depends on a brand and a common assistant joke.
7. I did not forget your birthday; I celebrated it in the wrong timezone,
   by 364 days.
   -> Neat arithmetic twist, but feels like a known one-liner shape.
8. I spent all day composing a birthday text so perfect that by midnight
   it had become a belated one.
   -> Relatable perfectionism; softer laugh, no surprise reversal.
9. I set an alarm for your birthday, turned it off half-asleep, and
   congratulated myself for remembering something important.
   -> Human and specific; ending explains rather than twists.
10. I added your birthday to my calendar as "SURPRISE - don't tell anyone,"
    and my calendar took that so seriously it never told me either.
    -> WINNER: a concrete, plausible human mistake (labelling the calendar
       entry), the quoted instruction sets up the trap, and "never told me
       either" reverses blame onto the calendar in the final three words.
       Short enough to land instantly, no brand, no familiar cake/dog frame.
"""

import os


LINE = (
    'I added your birthday to my calendar as "SURPRISE - don\'t tell anyone," '
    "and my calendar took that so seriously it never told me either."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
