"""Draw docs/demo.cast as docs/demo.gif, so the recording plays on the README page.

It replays the recorded events and adds nothing to them. Pillow is needed only here, so it is not a project dependency.
Usage: uv run --no-project --with pillow python scripts/cast_to_gif.py
"""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DOCS = Path(__file__).resolve().parent.parent / "docs"
FONTS = ("/System/Library/Fonts/Menlo.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
SIZE, LINE, PAD = 15, 20, 16
BG, FG, PROMPT = (16, 24, 38), (226, 232, 240), (147, 197, 253)
STEP = 0.09  # seconds: typing is grouped into frames of at least this length


def wrap(text: str, width: int) -> list[str]:
    rows: list[str] = []
    for line in text.replace("\r", "").split("\n"):
        rows += [line[i : i + width] for i in range(0, len(line), width)] or [""]
    return rows


def main() -> None:
    head, *body = (DOCS / "demo.cast").read_text(encoding="utf-8").splitlines()
    size = json.loads(head)
    events = [json.loads(line) for line in body if line]
    font = next((ImageFont.truetype(p, SIZE) for p in FONTS if Path(p).exists()), None)
    if font is None:
        raise SystemExit("no monospaced font found")
    box = (int(font.getlength("M") * size["width"]) + 2 * PAD, LINE * size["height"] + 2 * PAD)
    frames, times, text = [], [], ""
    for i, (at, _, data) in enumerate(events):
        text += data
        after = events[i + 1][0] if i + 1 < len(events) else at + 4
        if after - (times[-1] if times else 0) < STEP:
            continue
        image = Image.new("RGB", box, BG)
        draw = ImageDraw.Draw(image)
        for row, line in enumerate(wrap(text, size["width"])[-size["height"] :]):
            draw.text((PAD, PAD + row * LINE), line, font=font, fill=PROMPT if line.startswith("$ ") else FG)
        frames.append(image.quantize(16))
        times.append(after)
    lengths = [int(1000 * (b - a)) for a, b in zip([0.0, *times], times)]
    out = DOCS / "demo.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=lengths, loop=0, optimize=True)
    print(f"wrote docs/demo.gif, {len(frames)} frames, {round(sum(lengths) / 1000)} seconds, {out.stat().st_size // 1024} KiB")


if __name__ == "__main__":
    main()
