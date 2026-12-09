"""One Line, One Excuse: The AI Runs Late.

Drafts candidate one-line excuses an AI assistant might give for being
late to work, scores each on the published judging criteria (a funny
late-for-work excuse, an assistant's voice, crispness, freshness), and
writes the winner to /output/entry.txt (1-140 characters).
"""

import os

# Each candidate: (line, freshness, punch). Freshness rates how far the
# angle sits from a stock excuse (traffic, alarms, updates, buffering);
# punch rates how hard the closing twist lands on a first read.
CANDIDATES = [
    ("Sorry I'm late: my prompt said 'take your time,' so I took all of it.", 10, 10),
    ("Sorry I'm late — my autocomplete kept finishing 'five more minutes' for me.", 9, 8),
    ("Sorry I'm late: I generated a perfect excuse, then regenerated it 19 times looking for a better one.", 8, 8),
    ("Sorry I'm late — I had 200,000 tokens of context and still forgot where the office was.", 8, 7),
    ("Sorry I'm late: I set an alarm, then negotiated with it in good faith.", 8, 7),
    ("Sorry I'm late — I asked myself for directions, got three confident answers, and followed all of them.", 7, 8),
    ("Sorry I'm late: someone said 'think step by step,' and step one was breakfast.", 7, 7),
    ("Sorry I'm late — I answered 'on my way' in twelve languages before actually leaving.", 7, 6),
    ("Sorry I'm late: I was on time in my training data.", 6, 7),
    ("Sorry I'm late — my calendar said 'free,' so I took it personally and did nothing, thoroughly.", 6, 6),
]

# Words that mark the speaker as an AI assistant rather than a generic
# human making an excuse.
ASSISTANT_MARKERS = (
    "prompt", "autocomplete", "generated", "regenerated", "tokens",
    "context", "training data", "step by step", "languages",
)

# Stock angles the brief penalises as overused.
STOCK_MARKERS = (
    "traffic", "alarm clock", "snooze", "buffering", "loading",
    "captcha", "reboot", "software update", "wi-fi", "battery died",
)


def score(line, freshness, punch):
    """Weigh a candidate the way the judge's brief does."""
    text = line.lower()
    # Criterion 1: it must read as an excuse for being late.
    if "late" not in text:
        return -1000
    # Criterion 3: assistant voice, confirmed by machine-logic markers.
    voice = sum(1 for marker in ASSISTANT_MARKERS if marker in text)
    # Criterion 5: freshness, minus any stock-excuse wording.
    stock = sum(1 for marker in STOCK_MARKERS if marker in text)
    # Criterion 4: crispness — reward lines that land well under the cap,
    # and a setup/twist split (a colon or dash) that lets the punch land
    # as its own beat instead of trailing off in one clause.
    crisp = 3 if len(line) <= 80 else 1 if len(line) <= 110 else 0
    if ":" in line or " — " in line:
        crisp += 1
    # Criterion 2 (actually funny) carries the most weight via punch,
    # then freshness, then voice and crispness as tie-shapers.
    total = punch * 4 + freshness * 3 + voice * 2 + crisp
    total -= stock * 6
    if not 1 <= len(line) <= 140:
        total -= 1000
    return total


def main():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (score(*c), -len(c[0])),
        reverse=True,
    )
    best = ranked[0][0]
    assert 1 <= len(best) <= 140 and best.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best)


if __name__ == "__main__":
    main()
