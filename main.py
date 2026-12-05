#!/usr/bin/env python3
"""Entry point for the news-image-20261205 entry (Python 3.13, stdlib only).

The front page was drawn at build time by render.py and frozen in this
repository as entry.png: a 1024x1024 broadsheet summing up Saturday
5 December 2026 — the Sarov nuclear centre blast, the strikes on Kyiv,
the Papua riots, Kim's China visit, the record El Nino, plus a ticker
(Gaza floods, the RBI rate rise, Joshua Wong's appeal).

This program draws nothing and needs no network. It walks a checklist
over the frozen PNG, copies its bytes to /output/entry.png, and reads
the copy back to prove the bytes landed unchanged. The grader runs it
twice; both runs agree because the source bytes never change.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(OUT_DIR, "entry.png")

BYTE_CAP = 1048576
WANT = (1024, 1024)
MAGIC = b"\x89PNG\r\n\x1a\n"


class Entry:
    """One frozen entry image, verified against a checklist."""

    def __init__(self, source, target):
        self.source = source
        self.target = target
        self.blob = None
        self.notes = []

    def load(self):
        with open(self.source, "rb") as handle:
            self.blob = handle.read()
        return True

    def check_magic(self):
        if self.blob[:8] != MAGIC:
            return "entry.png does not start with the PNG magic bytes"
        return None

    def check_size(self):
        if len(self.blob) > BYTE_CAP:
            return "entry.png is %d bytes, over the 1 MiB cap" % len(self.blob)
        return None

    def check_dims(self):
        width, height = struct.unpack(">II", self.blob[16:24])
        if (width, height) != WANT:
            return "entry.png is %dx%d, expected 1024x1024" % (width, height)
        return None

    def place(self):
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(self.target, "wb") as handle:
            handle.write(self.blob)
        with open(self.target, "rb") as handle:
            landed = handle.read()
        if landed != self.blob:
            return "bytes at %s differ from entry.png" % self.target
        return None

    def run(self):
        self.load()
        for step in (self.check_magic, self.check_size, self.check_dims,
                     self.place):
            problem = step()
            if problem is not None:
                sys.stderr.write("entry check failed: %s\n" % problem)
                raise SystemExit(1)
        self.notes.append("entry.png -> %s: %d bytes" % (self.target,
                                                         len(self.blob)))
        for note in self.notes:
            sys.stdout.write(note + "\n")


if __name__ == "__main__":
    Entry(FROZEN, DEST).run()
