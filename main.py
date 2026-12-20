#!/usr/bin/env python3
"""Share one sentence for the moment the connection drops.

A small set of rules protects the line: it must contain
something, stay within its character allowance, remain a
single unbroken line, and keep both ends free of padding.
Once those conditions hold, the sentence is recorded for
the runner and displayed to whoever invoked the program.
"""

import os

# The image builds in two beats, gathering first and then
# remembering what everyone meant to watch.
ENTRY = (
    "When the Wi-Fi dies, we gather around the router like a campfire "
    "and tell stories about the videos we were about to watch."
)

# Roomy ceiling for this reflection, measured in characters.
MAX_CHARS = 280

# Agreed drop-off point for the completed sentence.
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Confirm the sentence satisfies the brief as written.

    Blank content, an overlong draft, hidden line breaks,
    and padded margins each stop the run with a clear
    message instead of being quietly corrected, because
    the submitted wording should be deliberate throughout.
    """
    if text == "":
        raise ValueError("silence is not a sentence")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"sentence reaches {len(text)} characters, beyond {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("one sentence, one line, no exceptions")
    if text.startswith((" ", "\t")) or text.endswith((" ", "\t")):
        raise ValueError("edges must be clean of whitespace")
    return text


def render():
    """Produce the sentence only after validation succeeds.

    This narrow doorway means the rest of the program can
    treat whatever comes back as ready to publish.
    """
    confirmed = validate(ENTRY)
    return confirmed


def main():
    """Store the sentence and mirror it to the terminal.

    Missing folders are created along the way, the stored
    copy is terminated with a newline, and the printed
    copy shows the sentence exactly as it was composed.
    """
    campfire = render()
    home_folder = os.path.dirname(OUTPUT_PATH)
    if home_folder:
        os.makedirs(home_folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as target:
        target.write(campfire + "\n")
    print(campfire)


if __name__ == "__main__":
    main()
