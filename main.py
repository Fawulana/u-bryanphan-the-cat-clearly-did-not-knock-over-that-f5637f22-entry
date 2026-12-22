#!/usr/bin/env python3
"""Write the entry picture: an innocent cat beside a knocked-over mug.

The artwork is a 1024x1024 JPEG asset shipped in this repository
(artwork.jpg). The program copies its bytes verbatim to the output
path, so every run is deterministic and offline. The competition gate
accepts a whole PNG or JPEG at /output/entry.png.
"""

import os
import sys

DEFAULT_OUTPUT = "/output/entry.png"
ASSET_NAME = "artwork.jpg"


def asset_path() -> str:
    """Locate the artwork asset next to this file, not the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def write_entry(output_path: str = DEFAULT_OUTPUT) -> str:
    with open(asset_path(), "rb") as fh:
        data = fh.read()
    # Fail loudly rather than emit a truncated picture: the asset must be
    # a whole JPEG (SOI..EOI markers) within the 1 MiB gate cap.
    if len(data) > 1_048_576 or not data.startswith(b"\xff\xd8") \
            or not data.endswith(b"\xff\xd9"):
        raise ValueError("artwork.jpg is not a whole JPEG within the cap")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "wb") as fh:
        fh.write(data)
    return output_path


def main(argv: list[str]) -> int:
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
