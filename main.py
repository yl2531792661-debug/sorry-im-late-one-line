"""Sorry I'm Late: The One-Line Excuse.

Angles drafted:
1. Sorry I'm late — I saw your message, composed three perfect replies in my head, sent none of them, and somehow that took two days.
2. Sorry, I read this in the shower, answered you out loud to the tiles, and my brain filed it under 'done'.
3. Sorry I'm late; I typed 'haha yes' at 9 a.m., got distracted by my own joke, and never pressed send.

Winner: Angle 2. Answering the tiles is a specific, believable scene, and filing it under 'done' explains the whole delay.
"""

import os
from pathlib import Path

ENTRY = "Sorry, I read this in the shower, answered you out loud to the tiles, and my brain filed it under 'done'."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "shower" in ENTRY and "tiles" in ENTRY, "apology must keep the shower reply to the tiles"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: the reply was composed in the shower, delivered to the
# tiles, and filed by the brain under done.
