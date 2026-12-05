"""news-image-20261205 — "Sum up 5 December's world news in one image".

The picture lives beside this program as entry.png: a front page of Saturday,
5 December 2026, drawn and typeset for this contest. The program's whole job
is to put those exact bytes at the grader's output path — /output/entry.png,
or MAKEFUN_OUTPUT_DIR/entry.png when that variable is set (the local stand-in
the kit documents). It reads nothing from the environment but that directory,
touches no network, and writes the same bytes on every run.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
NAME = "entry.png"

# The gate's limits (reference/gate.json): a whole PNG or JPEG of at most
# 1 MiB and at most 1024 by 1024 pixels. The gate refuses a picture past
# them; this program copies it either way and names each limit the picture
# is past on stderr, so a local run shows a problem before a submission.
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def output_dir() -> Path:
    """The directory the grader reads the entry from."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def picture_size(head: bytes) -> tuple[int, int] | None:
    """A PNG's or JPEG's (width, height) from its first bytes, or None.

    PNG: the signature, then the IHDR chunk carries big-endian dimensions.
    JPEG: walk the segments to the first frame header (SOF0-SOF15 except
    DHT, JPG and DAC), whose payload carries height then width.
    """
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if len(head) < 3 or head[:3] != b"\xff\xd8\xff":
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", head[at + 5 : at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            (segment_length,) = struct.unpack(">H", head[at + 2 : at + 4])
            at += 2 + segment_length
    return None


def picture_refusals(path: Path) -> list[str]:
    """Each gate limit the picture at `path` is past, one line each."""
    data = path.read_bytes()[: 4 * 1024 * 1024]
    nbytes = path.stat().st_size
    size = picture_size(data)
    found: list[str] = []
    if nbytes > MAX_BYTES:
        found.append(f"picture cap: {path.name} is {nbytes:,} bytes (max {MAX_BYTES:,})")
    if size is None:
        found.append(f"picture: {path.name} is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(f"picture cap: {path.name} is {size[0]}x{size[1]} pixels (max {MAX_WIDTH}x{MAX_HEIGHT})")
    elif size[0] < 1 or size[1] < 1:
        found.append(f"picture cap: {path.name} is {size[0]}x{size[1]} pixels (min 1x1)")
    if not found:
        return []
    facts = f"{nbytes:,} bytes" if size is None else f"{nbytes:,} bytes, {size[0]}x{size[1]} pixels"
    header = f"main.py: copied {path.name} ({facts}), but the gate refuses it ({len(found)} reason{'s' if len(found) > 1 else ''}):"
    return [header, *(f"  {line}" for line in found)]


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / NAME
    shutil.copyfile(SOURCE, target)
    # The contest runs the program twice and both runs must write the same
    # bytes; a short or torn copy would silently break that, so check the
    # landed file against the source before calling this run done.
    if target.read_bytes() != SOURCE.read_bytes():
        raise SystemExit(f"main.py: copy to {target} does not match {SOURCE.name}")
    for line in picture_refusals(SOURCE):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()
