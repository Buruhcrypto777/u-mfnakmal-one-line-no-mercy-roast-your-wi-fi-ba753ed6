"""One Line, No Mercy: Roast Your Wi-Fi.

Chosen entry (85 characters, gate 1-180):

    My router blinks like it's sending Morse code, and the message is
    always 'good luck'.

Why this line wins against the five judge criteria (lexicographic):

1. On-topic roast: it roasts the entrant's own Wi-Fi and the way it
   betrays them -- the router never actually connects, it just blinks.
2. The burn lands: every reader has watched a router blink while
   nothing loads. The complaint is precise (the blinking light, the
   dead connection) and recognisable; the sting -- it wishes you luck
   instead of connecting -- makes you wince a beat before laughing.
3. The surprise: the blinking light as Morse code is an angle the
   seasoned booker has not heard twice. The turn ("the message is
   always 'good luck'") lands in the last words, reframing a boring
   status LED as the router taunting you.
4. One breath: a single sentence, 85 characters, rhythm carries the
   punch straight to the end.
5. Repeatable: "my router sends me Morse code that just says good
   luck" is a dinner-table line.

Candidates drafted and scored (lexicographic, criteria 1-5):

1. "My router blinks like it's sending Morse code, and the message
   is always 'good luck'." (85) -- WINNER. Strong on all five: the
   freshest angle (blinking LED as Morse), precise burn, turn saved
   for the last words, one breath, repeatable.
2. "My router only works in one corner of the flat, so I pay rent
   for a studio and live in a triangle." (102) -- Runner-up. The
   "live in a triangle" turn is excellent and repeatable, but the
   one-corner complaint is a more familiar setup than the Morse
   light; loses on criterion 3.
3. "My Wi-Fi's idea of 5G is five minutes of buffering before it
   gives up." (74) -- Clever 5G wordplay, very short and punchy,
   but buffering is a well-worn complaint; loses on 3.
4. "My Wi-Fi has full bars and zero internet, like a bodybuilder
   who faints carrying the groceries." (108) -- Fresh comparison,
   precise burn, but the full-bars setup is the most-heard router
   joke of all; loses on 3.
5. "My Wi-Fi connects to everything except the internet, like a
   door that only opens onto a wall." (100) -- Surreal and fresh,
   precise "connected, no internet" burn, but the punch is a
   comparison rather than a turn; loses on 3 and 4.
6. "My Wi-Fi is the only thing in my life that ghosts me,
   apologizes with full bars, and does it again tomorrow." (118)
   -- Relatable, but "ghosting" is a worn metaphor and the line
   runs long; loses on 3 and 4.
7. "I pay for 100 Mbps and get a connection with the confidence of
   a dial-up modem on its deathbed." (99) -- Precise burn, but
   dial-up is a known trope; loses on 3.
8. "My router reboots itself more than I reboot my life choices,
   and neither of us has improved." (95) -- Funny self-deprecation,
   but the burn is aimed at the user, not the Wi-Fi; loses on 1
   and 2.
9. "My Wi-Fi has two settings: buffering, and buffering with full
   bars." (70) -- Short and punchy, but buffering is the most
   common complaint; loses on 2 and 3.
10. "My Wi-Fi's password is the only thing in this house with a
    job, and it still lets strangers in." (94) -- Weak burn, the
    complaint is not a recognisable betrayal; loses on 2.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 180

ENTRY = "My router blinks like it's sending Morse code, and the message is always 'good luck'."


def resolve_output_dir():
    """Return the output directory, honouring the platform fallbacks."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def validate_entry(text):
    """Enforce the gate: 1-180 UTF-8 characters, one line, not blank."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
