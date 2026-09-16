"""Remove baked-in checkerboard backgrounds from mascot PNGs; write true RGBA."""

from __future__ import annotations

from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MASCOTS = ROOT / "public" / "mascots"
BRAND = ROOT / "docs" / "brand"
BACKUP = MASCOTS / "_backup"


def remove_checkerboard(src: Path, dst: Path) -> None:
    rgb = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32)
    h, w, _ = rgb.shape
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    sat = mx - mn
    luma = 0.299 * r + 0.587 * g + 0.114 * b

    # Near-neutral bright greys = checkerboard tiles
    candidate = (sat <= 14) & (luma >= 210)

    visited = np.zeros((h, w), dtype=bool)
    bg = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()

    def try_seed(y: int, x: int) -> None:
        if 0 <= y < h and 0 <= x < w and not visited[y, x] and candidate[y, x]:
            visited[y, x] = True
            bg[y, x] = True
            q.append((y, x))

    for x in range(w):
        try_seed(0, x)
        try_seed(h - 1, x)
    for y in range(h):
        try_seed(y, 0)
        try_seed(y, w - 1)

    while q:
        y, x = q.popleft()
        for dy, dx in (
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1),
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1),
        ):
            ny, nx = y + dy, x + dx
            if not (0 <= ny < h and 0 <= nx < w) or visited[ny, nx]:
                continue
            # Slightly looser fringe for compression noise next to known bg
            if candidate[ny, nx] or (
                bg[y, x] and sat[ny, nx] <= 18 and luma[ny, nx] >= 205
            ):
                visited[ny, nx] = True
                bg[ny, nx] = True
                q.append((ny, nx))

    alpha = np.where(bg, 0, 255).astype(np.uint8)
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[:, :, 0] = np.clip(r, 0, 255).astype(np.uint8)
    out[:, :, 1] = np.clip(g, 0, 255).astype(np.uint8)
    out[:, :, 2] = np.clip(b, 0, 255).astype(np.uint8)
    out[:, :, 3] = alpha

    # Soft ground shadow under feet → translucent charcoal
    yy, xx = np.ogrid[:h, :w]
    under = (
        (yy > int(h * 0.72))
        & (yy < int(h * 0.92))
        & (xx > int(w * 0.28))
        & (xx < int(w * 0.72))
    )
    shadow_mask = (
        (~bg) & (sat <= 22) & (luma >= 165) & (luma <= 235) & under
    )
    if shadow_mask.any():
        strength = np.clip((252 - luma) / 70.0, 0, 1)
        out[shadow_mask, 0] = 40
        out[shadow_mask, 1] = 40
        out[shadow_mask, 2] = 45
        out[shadow_mask, 3] = np.clip(strength[shadow_mask] * 95, 0, 120).astype(
            np.uint8
        )

    result = Image.fromarray(out, "RGBA")
    result.save(dst, "PNG")

    zeros = int((out[:, :, 3] == 0).sum())
    partial = int(((out[:, :, 3] > 0) & (out[:, :, 3] < 255)).sum())
    opaque = int((out[:, :, 3] == 255).sum())
    print(
        f"{src.name}: transparent={zeros} partial={partial} opaque={opaque} "
        f"pct_t={100 * zeros / (h * w):.1f}%"
    )
    rgba = np.asarray(result)
    print("corners:", rgba[0, 0].tolist(), rgba[0, -1].tolist())


def main() -> None:
    BACKUP.mkdir(exist_ok=True)
    welcome = MASCOTS / "viking-mascot-welcome.png"
    stand = MASCOTS / "viking-mascot.png"

    Image.open(welcome).save(BACKUP / "viking-mascot-welcome-rgb.png")
    Image.open(stand).save(BACKUP / "viking-mascot-rgb.png")

    remove_checkerboard(welcome, welcome)
    remove_checkerboard(stand, stand)

    if BRAND.exists():
        Image.open(welcome).save(BRAND / "viking-mascot-welcome.png")
        Image.open(stand).save(BRAND / "viking-mascot.png")
        print("synced docs/brand")

    # Final verification
    for name in ("viking-mascot-welcome.png", "viking-mascot.png"):
        im = Image.open(MASCOTS / name)
        assert im.mode == "RGBA", f"{name} mode={im.mode}"
        a = np.asarray(im)[:, :, 3]
        assert (a == 0).any(), f"{name} has no transparent pixels"
        # Corners must be transparent (no baked checker)
        px = np.asarray(im)
        assert px[0, 0, 3] == 0 and px[0, -1, 3] == 0, f"{name} corners not clear"
        print(f"OK {name}: mode={im.mode} size={im.size}")


if __name__ == "__main__":
    main()
