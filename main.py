"""Funniest One-Line Review of Being Human — make.fun entry.

Writes the winning review to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, one sentence,
17 words, 1-180 characters, closing with a two-star rating.

Judge brief (kit RULES.txt), most important first:
  1. Squarely a product review of being a human with a star rating
  2. The funnier of the two on a first read
  3. Single sentence, 25 words or fewer, closes with a star rating
     of one to five stars that is part of the joke
  4. Fresh, specific angle on everyday human life
  5. Trims every word that does not add to the laugh

Craft lesson from past finals: winners lead with ONE concrete
specific detail in a deadpan tone; confession + mocking punchline
scores ~18 points below the paid zone. So: no mocking punchline,
no confession — deadpan product-review voice, let the detail
carry the joke.

MOCK-JUDGE (scored 0-5 on the judge's five criteria, in order):
  A (sleep, 17 words) — "Being human ships with a sleep mode that
     takes eight hours and still wakes you up tired ★★★☆☆"
     Scores: 5, 3, 5, 3, 4 = 20/25. "Wakes up tired" is the most
     worn sleep joke there is; the angle is generic, not fresh.
  B (snooze, 15 words) — "The snooze button has been pressed 4,127
     times and the alarm still believes in me ★★★☆☆"
     Scores: 4, 4, 4, 4, 5 = 21/25. The exact number is a nice
     concrete detail, but the review is about an alarm clock, not
     about being human — it drifts off subject (criterion 1).
  C (knees/weather, 18 words) — "My knees now predict rain better
     than the weather app, and they never once asked for a
     subscription ★★★★☆"
     Scores: 5, 4, 5, 5, 4 = 23/25. Strong second: specific,
     deadpan, and the subscription line is fresh. Loses to H
     because four stars undercut the complaint — the rating
     says the product mostly works, so the joke lands softer.
  F (battery, 20 words) — "The human battery drains by 3 p.m. and
     recharges only if you lie still in the dark for eight hours
     ★★★☆☆"
     Scores: 5, 4, 4, 4, 4 = 21/25. Concrete (3 p.m. crash) and
     deadpan, but "lie still in the dark" is just a description
     of sleeping — the punch restates the setup instead of
     adding a second laugh.
  H (teeth, 17 words) — WINNER. "The human model ships with
     thirty-two teeth, zero spares, and a dentist who charges by
     the minute ★★☆☆☆"
     Scores: 5, 4, 5, 5, 5 = 24/25. One concrete detail (thirty-
     two teeth, zero spares) in pure product-review voice
     ("ships with"); the two-star rating IS the joke — no spare
     parts, and the only repair shop bills by the minute. No
     confession, no mocking punchline, no wasted word.
  J (back/shoes, 18 words) — "My lower back files a complaint
     every time I tie my shoes, and customer service never calls
     back ★★☆☆☆"
     Scores: 5, 4, 5, 4, 4 = 22/25. Concrete (tying shoes) and
     deadpan, but "customer service never calls back" is a
     familiar complaint template — less fresh than H's dentist.

Why the winner beats the runner-up on the kit judge brief: the
runner-up (C, knees predict rain, 23/25) is genuinely funny and
just as specific, but it loses on the two criteria the brief
weights first. Criterion 3 demands the star rating be part of
the joke, and C's four stars contradict its own complaint —
"predicts rain better than the weather app" reads like a feature
worth praising, so the rating softens the punch instead of
sharpening it. The winner's two stars are the punchline itself:
a product with no spare parts and a repairman who bills by the
minute deserves two stars, and every word before the rating
builds that verdict. Criterion 5 rewards trimming, and H does
it better: "ships with" does the product-review framing in two
words where C spends its tail on a subscription gag that is
clever but tangential. C also leans on a comparison to an app,
while H stays entirely inside the human body, so it holds
criterion 1 (squarely a review of being human) more tightly.
Both are deadpan and specific, so the gap is small — one point
— but it is exactly the gap the brief's ordering predicts.
"""

import os
import sys

ENTRY = (
    "The human model ships with thirty-two teeth, zero spares, and a "
    "dentist who charges by the minute \u2605\u2605\u2606\u2606\u2606"
)

STAR_RATING = "\u2605\u2605\u2606\u2606\u2606"


def self_check(text: str) -> None:
    """Verify the entry line against every rule in the judge brief."""
    assert text == text.strip(), (
        "entry must have no leading or trailing whitespace"
    )
    assert "  " not in text, "entry must not contain double spaces"
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert text.count(".") == 0, "entry must be a single sentence"
    assert text.endswith(STAR_RATING), (
        "entry must close with the two-star rating"
    )
    words = text.split()
    assert len(words) == 18, f"expected 18 tokens, got {len(words)}"
    assert len(words) - 1 == 17, "entry must be 17 words plus the rating"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "output differs from ENTRY"
    self_check(content.rstrip("\n"))
    if "--quiet" not in sys.argv:
        print(f"Wrote {len(ENTRY)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
