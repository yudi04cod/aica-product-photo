#!/usr/bin/env python3
"""Aica Product Photo — make.fun entry.

Writes one deterministic text (max 780 characters, under 120 words,
newlines allowed) to /output/entry.txt, falling back to
./output/entry.txt.
"""
import os
import sys

TEXT = """PRODUCT PHOTO FORMULA (fill the brackets, keep the rest locked):
"[PRODUCT] on [BACKGROUND: seamless matte white / soft beige / brand color], studio softbox key light upper-left, gentle fill, soft shadow lower-right, camera at [ANGLE: 45-degree hero / straight-on / flat-lay], 85mm lens, f/8, product fills 70% of frame, crisp label, subtle reflection, premium e-commerce style, no props unless listed, no text, no watermark."
EXAMPLE: "Matte black ceramic pour-over kettle on seamless soft beige, studio softbox key light upper-left, gentle fill, soft shadow lower-right, camera at 45-degree hero angle, 85mm lens, f/8, kettle fills 70% of frame, crisp logo, subtle reflection, premium e-commerce style, no props, no text, no watermark."""
MAX_CHARS = 780
MAX_WORDS = 119


def validate(text):
    if not text or text != text.strip():
        raise ValueError("empty or padded text")
    if len(text) > MAX_CHARS:
        raise ValueError("text exceeds %d characters" % MAX_CHARS)
    if len(text.split()) > MAX_WORDS:
        raise ValueError("text exceeds %d words" % MAX_WORDS)
    for ch in text:
        if ch == "\n":
            continue
        if ch == "\r" or ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("control character in text")
    text.encode("utf-8").decode("utf-8")
    return text


def output_path():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    payload = validate(TEXT)
    if not payload.endswith("\n"):
        payload += "\n"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
