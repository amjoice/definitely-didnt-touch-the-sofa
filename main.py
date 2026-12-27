"""Write the entry image to /output/entry.png.

The picture is pre-rendered and shipped beside this program as entry.png;
the grading sandbox has no image libraries, so this uses only the
standard library to copy the bytes out unchanged.
"""

import pathlib
import shutil


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        source = pathlib.Path.cwd() / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    destination = pathlib.Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
