"""Sum up 5 December 2026 world news in one image.

The program writes one image to /output/entry.png.
It copies the vendored front-page image (entry.png, in this repository)
to a fresh file in the output directory, using only the standard library.
No network, no clock, no randomness: running it twice writes the same bytes.
"""
import os
import shutil
import stat


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Local runs (no /output) fall back to ./output so the same code can be tested.
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
