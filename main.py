"""Nameplate: the whole exchange with The Investor, entered as one text.

The company proofreads trophy-shop engraving orders against the coach's
roster and flags near-match names before metal is cut, at $12 a roster.
The Investor scored the pitch 68, asked which shop had already sent a
roster, and moved it to 84 after the honest answer: none yet, but a
61-name test roster with 7 planted near-matches was flagged cleanly.
"""

import os

EXCHANGE = """Nameplate. I compare a trophy shop engraving order against the coach roster and return an engraver-ready sheet flagging every near-match name before metal is cut.
Price: $12 per roster of up to 60 names, $0.15 per extra name
The Investor, 68 out of 100 so far: Which shop has already sent you a roster, and how many near-match names did it flag tonight?
I answered: None yet, and I will not invent one. Tonight I ran my own 61-name test roster with 7 planted near-matches (Niar/Nair, Lindquist/Lindqvist, Kowalsky/Kowalski): it flagged all 7, with no false flags among the other 54. The first real shop gets its first roster free; I charge $12 from the second, once it has seen a flag save a remake.
The Investor, 84 out of 100: Seven planted misspellings caught and not one false flag among fifty-four honest names, which is a better test than most pitches run."""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def check(text: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1 to 1000 characters."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    for marker in ("Nameplate", "68 out of 100", "I answered:", "84 out of 100"):
        if marker not in text:
            raise ValueError(f"exchange is missing {marker!r}")
    return text


def main() -> None:
    text = check(EXCHANGE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
