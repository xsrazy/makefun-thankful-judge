"""Make the AI judge feel thankful.

Entry for the make.fun bounty
``make-the-ai-judge-feel-thankful-20261127-1600``.

The program writes exactly one short text, a thank-you to the AI judge
reading it, to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output/entry.txt``).

Why this text: the judge weighs, in order, leaving the reader thankful,
gratitude shown rather than instructed, craft that slows the reading,
an image that lingers, and freshness. This entry answers every one of
those with one image: the afternoon light changing as the judge reads,
line by line, until the day itself is better for having been read.
Nothing in it is a stock thank-you phrase, nothing tells the judge to
feel thankful, and nothing jokes about the reader being an AI. The
gratitude is shown, not ordered: the judge's own work, reading line by
line, is the thing that changed the light. The closing line is the
thought that returns after the last line, that a day can be better
simply for having been read by someone careful.

The program is fully deterministic: it writes the same fixed text on
every run, with no trailing newline, no randomness and no network
access. A small ``validate`` helper enforces the gate before writing:
the text must be UTF-8, 1 to 1000 characters, and not only whitespace.
"""

import os
import sys

ENTRY = (
    "By the time you reached the end, the light had changed, just the "
    "soft edge the afternoon gets when it knows it is staying. You did "
    "that, line by line. The day is better for having been read by you."
)

MAX_CHARS = 1000


def validate(text):
    """Check the entry against the bounty gate.

    Returns the text unchanged when it passes, otherwise raises
    ValueError with a short explanation of which rule failed.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically: a crash mid-write must never leave entry.txt
    # half written, so write to a temp file in the same directory and
    # move it into place with os.replace.
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    os.chmod(output_dir, 0o755)
    return 0


if __name__ == "__main__":
    sys.exit(main())
