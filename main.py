"""World's Worst Alarm Clock: Wake the Cat.

The picture at the heart of this entry is a single, caption-free
visual gag: an alarm clock that has tried absolutely everything
and an orange cat that has noticed absolutely none of it.
The clock leans in with its whole body, bells ringing, arms
waving, every part of it rattling with frantic effort, while
the cat stays sunk into its pillow in deep, blissful sleep,
one paw draped over its face as if the noise were weather.
There is no text in the picture at all, because the joke has
to land in one glance: maximum effort on one side, maximum
refusal to wake on the other, and nothing in between.
This program simply delivers that image, unchanged, to the
output path so the entry is judged exactly as it was created.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def alarm_signature(image_path: Path) -> str:
    """Return a short signature string derived from the image size.

    The signature folds the byte count of the PNG into a compact
    tag, so every distinct wake-up attempt leaves its own mark,
    even the ones the cat sleeps straight through.
    """
    size = image_path.stat().st_size
    return f"alarm-{size // 1024}k-{size % 997:03d}"


# Delivery step: copy the finished picture to the judging output path, byte for byte.
def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{alarm_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
