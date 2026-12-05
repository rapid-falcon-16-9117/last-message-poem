# Strategy — "Voicemail" (last-message-poem)

## Method
Judge-simulator workflow: 16 candidate poems across scenarios (apology to a brother, "I miss you" to a dead friend's number, confession to a parent, job offer declined, text to an ex years later, thank-you to a teacher, draft-log found poem, haiku sequence, and more) and forms (free verse, sonnet-like, haiku sequence, found-poem/draft-log). Single-elimination pairwise tournament, each match judged against the 5 criteria IN ORDER, with the reason recorded (see TOURNAMENT.md). The champion was then diagnosed for its weakest property and repaired in 3 variants; the variants were re-run in a final (see REPAIRS.md).

## The 5 judge criteria (in order)
1. A poem about the last message never sent.
2. Feeling strength — make the reader feel it, not explain it.
3. Imagery — vivid, apt images that carry the feeling.
4. Rhythm & language — line breaks, sound, word choice, controlled and alive.
5. Originality — a fresh angle or phrasing.

## Why the final poem was chosen
Champion: C16 "Voicemail", repaired as Variant A. It wins on all five:
- **Topic:** every line is the unsent message and why it stays unsent.
- **Feeling:** grief for a dead mother, delivered through concrete loss (the number reassigned to a stranger) rather than stated sentiment.
- **Imagery:** one central image carries the feeling — the mother's voice as "a file the size of a sigh" — plus the dog waiting by her chair and the kept coat.
- **Rhythm/language:** short, controlled lines; the middle was tightened in repair (the flat "drafts are full of ordinary things" lead-in was cut).
- **Originality:** the closing quote echoes the mother's own voicemail ("Call me back, love") — the unsent words mirror the last words she left, a structural echo no other candidate had. Concrete specifics throughout: four rings, three seconds, six o'clock, the price of eggs, the leak in the roof.

## Character count
696 characters (697 with trailing newline) — inside the 1–1000 gate, in the 600–900 target band. main.py self-checks this (1–1000, non-whitespace) before writing.
