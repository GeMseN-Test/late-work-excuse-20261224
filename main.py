import os

# A five-minute favour at reception becomes a permanent job.
# The two exact times, 8:55 and 9:02, make the escalation
# concrete: seven minutes is all it took for the office to
# engrave a nameplate. The twist lands in the last words and
# nothing explains it afterwards, so the line stays speakable
# in one breath at a desk, exactly how a late excuse is blurted.
# Politeness trap: the small courtesy is still running at the end.
ENTRY = (
    "Sorry I'm late. I covered reception for five minutes "
    "at 8:55; by 9:02 they'd engraved my nameplate."
)


def validate(text):
    # Gate: UTF-8 text of 1 to 140 characters, one line.
    if not 1 <= len(text) <= 140:
        raise ValueError("entry length out of range")
    if "\n" in text or "\r" in text or not text.strip():
        raise ValueError("entry must be one nonblank line")
    if text != text.strip():
        raise ValueError("entry must not pad its edges")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
