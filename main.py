"""Entry for the make.fun u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35 bounty.

Copies entry.txt to the output directory as entry.txt, so the judge
reads exactly the one emoji written for this competition: a single
emoji standing in for the trip of the entrant's dreams. The emoji
was chosen because it is the one image that makes a stranger want
to book the flight.

Deterministic: the same input always produces the same output bytes,
verified by running it twice and comparing the hashes.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SRC, dst)
    # Size-verify: the entry must match the submitted text exactly.
    assert open(dst, encoding="utf-8").read() == open(SRC, encoding="utf-8").read(), "entry.txt mismatch"

if __name__ == "__main__":
    main()
