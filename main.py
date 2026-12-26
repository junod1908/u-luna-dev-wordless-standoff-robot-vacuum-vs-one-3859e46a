"""Write the wordless standoff picture to /output/entry.png."""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # Gate: whole PNG, 1024x1024, at most 1 MiB.
    with open(source, "rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"unexpected size {width}x{height}"
    assert os.path.getsize(source) <= 1024 * 1024, "entry.png over 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
