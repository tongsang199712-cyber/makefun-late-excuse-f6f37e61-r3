"""ExcuseMe — App Store description entry.

Writes one App Store description for a late-excuse app to entry.txt
under MAKEFUN_OUTPUT_DIR, falling back to /output. The description
embeds the entry's funniest one-line excuse as a worked example.

Form checks enforced here:
- gate: UTF-8 text of 1 to 500 characters, not only whitespace
- the embedded excuse, standalone, is at most 160 characters
- the opening sentence states what the app does and its benefit
- a short bulleted feature list keeps the pitch scannable
- the closing line invites the reader to download
"""

import os
from pathlib import Path

APP_NAME = "ExcuseMe"

EXCUSE = (
    "I joined the wrong 9 a.m. meeting, presented my slides to strangers "
    "for 20 minutes, and they applauded \u2014 then asked about the budget."
)

# The bullet quotes the excuse without "my slides" so the full
# description stays inside the 500-character gate.
EXCUSE_IN_LISTING = (
    "I joined the wrong 9 a.m. meeting, presented to strangers "
    "for 20 minutes, and they applauded \u2014 then asked about the budget."
)

OPENING = (
    "ExcuseMe turns being late into a story your boss wants to hear. "
    "Tap once for a fresh excuse matched to your delay, then copy, "
    "text, or rehearse it in 10 seconds."
)

FEATURES = (
    "500+ one-liners for traffic, trains, tech, and chaos \u2014 like "
    f"'{EXCUSE_IN_LISTING}'",
    "Tone slider: sincere, cheeky, or professional",
    "Save favorites and track which worked",
)

CLOSING = "Download ExcuseMe and arrive late, but legendary."

GATE_MAX = 500
EXCUSE_MAX = 160


def build_entry() -> str:
    assert 1 <= len(EXCUSE) <= EXCUSE_MAX, "excuse must be 1..160 chars"
    assert "\n" not in EXCUSE, "excuse must stay on one line"
    assert OPENING.startswith(APP_NAME), "listing must open with the app"
    first_sentence = OPENING.split(".")[0]
    assert "being late" in first_sentence, "benefit must land in sentence one"
    assert "boss" in first_sentence, "benefit must name who it convinces"
    assert len(FEATURES) == 3, "feature list must stay brief and scannable"
    assert all(feature.strip() for feature in FEATURES), "no empty features"
    assert EXCUSE_IN_LISTING in FEATURES[0], "listing must show the excuse"
    assert CLOSING.startswith("Download"), "closing must invite download"

    bullets = "\n".join(f"\u2022 {feature}" for feature in FEATURES)
    entry = f"{OPENING}\n\n{bullets}\n\n{CLOSING}"

    assert entry.strip(), "entry must not be only whitespace"
    assert 1 <= len(entry) <= GATE_MAX, f"entry is {len(entry)} chars, over gate"
    assert "  " not in entry, "entry must not contain double spaces"
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = build_entry()
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    tmp = target / "entry.txt.tmp"
    tmp.write_text(entry, encoding="utf-8")
    tmp.replace(path)
    assert path.read_text(encoding="utf-8") == entry, "readback mismatch"
    print(f"wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    main()
