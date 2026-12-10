# Idea: the printer is a cat

The brief is one sentence (1–160 characters) that is the funniest excuse
for why the printer never works exactly when you need it most. The judge
compares excuses two at a time and weighs, in order: (1) it is a
one-line excuse for the printer failing at the worst possible moment;
(2) a real laugh from a surprise or a sharp observation, not a groan, a
thudding pun or a shrug; (3) it works as one spoken line, no setup, no
second beat, no explaining after the punchline; (4) it sounds fresh,
nothing borrowed from the stock lines about paper jams, toner and error
codes; (5) it sounds like something an actual person would blurt out at
the machine, in their own voice.

## Candidates

1. **(118 chars, chosen)** "My printer only works when nothing depends
   on it, like a cat that only sits on your lap when you're about to
   stand up."
2. **(128 chars)** "I swear my printer can smell a deadline, because it
   worked perfectly all week and died the second I actually needed it."
3. **(104 chars)** "My printer didn't break, it just saw the deadline
   and decided today was a great day to retire."
4. **(95 chars)** "It says it's out of cyan, which is impressive for a
   black-and-white document."

## Why the first one won

- **(1) On subject, worst moment:** "only works when nothing depends
  on it" is the whole brief in one clause — the printer fails exactly
  when the stakes are highest. Nothing in it is a general rant about
  printers; the failure and the deadline are the same sentence.
- **(2) Real laugh, surprise:** the cat comparison is the surprise.
  Everyone knows the printer's timing is malicious; nobody expects the
  explanation to be that it behaves like a cat. The twist lands on
  first read and needs no second beat.
- **(3) One spoken line:** it is a single breath — premise, then the
  comparison that is the punchline. Nothing after the punchline explains
  it.
- **(4) Fresh:** no paper jam, no toner, no error code, no "out of
  ink" — the three stock lines the brief warns about are all absent.
  The printer-as-cat framing is not a standard printer joke.
- **(5) A person's voice:** "My printer only works when…" is exactly
  how someone complains out loud at the machine; the cat image is
  something a person would actually say, not a slogan or a corporate
  joke.

## Why the others lost

- Candidate 2 has a strong blurted voice ("I swear…"), but its premise
  is the obvious one every entry will state — worked fine all week,
  died when needed — and "smell a deadline" is a thin twist on it.
  Weaker on 4 than the cat line, and it says the same thing twice.
- Candidate 3 is cute personification, but "decided today was a great
  day to retire" lands soft: no sharp observation, no surprise after
  the setup, and the joke is really about the printer quitting, not
  about it failing at the worst moment. Weakest on 2.
- Candidate 4 is the classic out-of-cyan gag — the exact recycled toner
  meme the brief warns against in criterion 4. It is also a rant about
  the printer's message rather than an excuse for the failure at the
  worst moment, so it loses on 1 as well.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, at most
160 characters (the gate), exactly one sentence (one terminal period,
no ". " inside, no ! or ?), English ASCII text, family friendly, and
naming the printer failing when it is needed most — and exits non-zero
if validation fails. The write is atomic (temp file + rename) and the
file is read back and re-checked against the validated line.
