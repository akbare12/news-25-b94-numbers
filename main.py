#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261125 (NUMBERS variant, b94).

The entry image is rendered at build time by gen.py (PIL) and committed to
this repository as entry.png. The grader runs this program with the standard
library only, in a sandbox with no network and a read-only repository, so
this program does nothing but copy that committed image to the output
directory the grader names. It imports nothing beyond the standard library.

What the image sums up — Wednesday 25 November 2026, 40 stories, 10 regions:
  1. Trump announces new tariffs on 14 trading partners (China 20%).
  2. The Kospi crashes 6.16% to 4,697.51 in an AI-chip sell-off.
  3. Shenzhou-24 docks at Tiangong with the first foreign astronaut
     aboard China's space station, Pakistan's Zeeshan Ali.
  Plus 10 more panels (Bogor gold mine, Cairo tanker fire, Cartagena
  hostages, Gaza, the Australia-Solomons pact, the Iowa blast, Abrego
  Garcia in Madrid, US GDP at 4.3%, the delayed Macy's parade, Sudan)
  and 27 further stories in the ALSO column, a six-figure NUMBERS strip,
  a UTC timeline, a world map with numbered pins, a HOW SURE legend
  (C = confirmed, R = reported, CL = claim) and a DATE CHECK box that
  names the other days' events left out. Every story is dated Wednesday
  25 November 2026; nothing in the image comes from another day.

Layout (1024x1024): navy kicker bar, serif masthead date, red sub-kicker,
NUMBERS strip, UTC strip, 10-segment region bar, 3 hero panels, 10 cards
in two rows of five, map + ALSO column, legend, DATE CHECK. All pictures
are drawn in code; there are no photographs.

Run locally the way the grader does:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The program writes exactly one file, out/entry.png, byte-identical to the
entry.png committed in this repository, and prints its size and sha256.
"""
import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
# The sha256 of the committed entry.png, recorded when gen.py rendered it.
# Kept as a check, not as the image itself: the bytes always come from the
# file in the repository, never from this listing.
EXPECTED_SHA256 = "574be90ffc5c8dc64c26e30ae77a4ba70f7a8cd9e3bcaa205ed6699d7eaf2ac3"


def repo_root():
    """Directory holding this program, which is the repository root."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output directory, defaulting to ./out for local runs."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out:
        return "out"
    return out


def sha256_file(path):
    """sha256 hex digest of a file, read in blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def copy_entry(source, destination):
    """Copy the committed image to the output path, then verify it."""
    shutil.copyfile(source, destination)
    got = sha256_file(destination)
    want = sha256_file(source)
    if got != want:
        raise SystemExit("copy mismatch: %s != %s" % (got, want))
    return got


def main(argv):
    """Copy entry.png from the repository into MAKEFUN_OUTPUT_DIR."""
    root = repo_root()
    source = os.path.join(root, SOURCE_NAME)
    if not os.path.isfile(source):
        raise SystemExit("missing source image: %s" % source)
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    destination = os.path.join(outdir, OUTPUT_NAME)
    digest = copy_entry(source, destination)
    size = os.path.getsize(destination)
    print("wrote %s (%d bytes, sha256 %s)" % (destination, size, digest))
    if EXPECTED_SHA256 != "PLACEHOLDER" and digest != EXPECTED_SHA256:
        print("warning: digest differs from the recorded one", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
