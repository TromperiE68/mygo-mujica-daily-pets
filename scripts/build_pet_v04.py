#!/usr/bin/env python3
"""
v0.4.0 crisp-retro pixel .codex-pet builder (64x70 logical grid -> 3x NEAREST -> 192x210 cells).
Supports Base 9 rows + up to 10 optional v0.4.0 extended rows (max 19 rows at 8 cols = 1536x3990, 23.38 MiB RGBA).
Enforces all Orca PetAssetLoader v0.4.0 safety caps and outputs dark QA contact sheet + animated GIF showcase.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

LOGICAL_W = 64
LOGICAL_H = 70
SCALE_INT = 3
CELL_W = LOGICAL_W * SCALE_INT   # 192
CELL_H = LOGICAL_H * SCALE_INT   # 210
COLS = 8

BASE_ROWS = [
    ("idle", 6, [1200, 420, 140, 140, 160, 1100]),
    ("running-right", 8, [110, 110, 110, 110, 110, 110, 110, 110]),
    ("running-left", 8, [110, 110, 110, 110, 110, 110, 110, 110]),
    ("waving", 4, [180, 220, 220, 220]),
    ("jumping", 5, [120, 130, 190, 130, 200]),
    ("failed", 8, [180, 200, 240, 240, 240, 220, 180, 260]),
    ("waiting", 6, [320, 220, 260, 260, 240, 320]),
    ("running", 6, [160, 150, 150, 180, 150, 200]),
    ("review", 6, [320, 220, 340, 220, 280, 320]),
]

OPTIONAL_DEFAULTS = {
    "thinking": (4, [380, 260, 360, 260]),
    "reading": (6, [320, 220, 160, 320, 220, 260]),
    "coding": (6, [140, 140, 160, 140, 140, 180]),
    "running_cmd": (6, [160, 140, 180, 140, 160, 200]),
    "searching": (6, [240, 200, 260, 240, 200, 260]),
    "compacting": (6, [200, 180, 200, 180, 200, 240]),
    "asking": (4, [300, 200, 300, 260]),
    "proud": (6, [180, 160, 220, 180, 160, 320]),
    "handoff": (6, [220, 180, 240, 220, 180, 240]),
    "question": (4, [280, 200, 280, 240]),
    "reply": (6, [200, 180, 220, 200, 180, 240]),
    "dispatch": (6, [200, 160, 260, 180, 180, 240]),
    "worker_done": (6, [220, 180, 260, 200, 200, 280]),
    "collab": (6, [200, 180, 220, 200, 180, 240]),
}

MAX_CELL = 1024
MAX_SHEET = 4096
MAX_DECODED_BYTES = 33_554_432  # 32 MiB
MAX_PET_JSON_BYTES = 262_144    # 256 KB
MAX_FRAMES_PER_ANIM = 256


def remove_chroma_floodfill(img: Image.Image, key_mode: str) -> Image.Image:
    """key_mode: 'green' (#00FF00) or 'magenta' (#FF00FF)"""
    arr = np.array(img.convert("RGBA"), dtype=np.int16)
    h, w, _ = arr.shape
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    if key_mode == "green":
        max_other = np.maximum(r, b)
        excess = g - max_other
        strong = (g >= 120) & (excess >= 45)
        halo = (g >= 80) & (excess >= 20)
        enclosed = (g >= 150) & (excess >= 65)
    elif key_mode == "magenta":
        min_rb = np.minimum(r, b)
        excess = min_rb - g
        strong = (min_rb >= 120) & (excess >= 45) & (np.abs(r - b) <= 75)
        halo = (min_rb >= 80) & (excess >= 20) & (np.abs(r - b) <= 85)
        enclosed = (min_rb >= 150) & (excess >= 65) & (np.abs(r - b) <= 65)
    else:
        raise ValueError(f"Unsupported key_mode: {key_mode}")

    bg = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        if strong[0, x]:
            bg[0, x] = True
            q.append((0, x))
        if strong[h - 1, x]:
            bg[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if strong[y, 0] and not bg[y, 0]:
            bg[y, 0] = True
            q.append((y, 0))
        if strong[y, w - 1] and not bg[y, w - 1]:
            bg[y, w - 1] = True
            q.append((y, w - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not bg[ny, nx] and strong[ny, nx]:
                bg[ny, nx] = True
                q.append((ny, nx))

    bg |= enclosed

    for _ in range(2):
        padded = np.pad(bg, 1, mode="constant", constant_values=True)
        adj_bg = (
            padded[:-2, 1:-1]
            | padded[2:, 1:-1]
            | padded[1:-1, :-2]
            | padded[1:-1, 2:]
        )
        bg |= adj_bg & halo

    padded = np.pad(bg, 1, mode="constant", constant_values=True)
    adj_bg = (
        padded[:-2, 1:-1]
        | padded[2:, 1:-1]
        | padded[1:-1, :-2]
        | padded[1:-1, 2:]
        | padded[:-2, :-2]
        | padded[:-2, 2:]
        | padded[2:, :-2]
        | padded[2:, 2:]
    )

    out = arr.copy()
    out[bg, 3] = 0
    out[bg, 0:3] = 0

    if key_mode == "green":
        edge_spill = (~bg) & adj_bg & (excess > 5)
        out[:, :, 1] = np.where(edge_spill, np.minimum(out[:, :, 1], max_other), out[:, :, 1])
    else:
        edge_spill = (~bg) & adj_bg & (excess > 8) & (np.abs(r - b) <= 80)
        avg_clamp = (out[:, :, 1] + np.minimum(out[:, :, 0], out[:, :, 2])) // 2
        out[:, :, 0] = np.where(edge_spill, np.minimum(out[:, :, 0], avg_clamp + 12), out[:, :, 0])
        out[:, :, 2] = np.where(edge_spill, np.minimum(out[:, :, 2], avg_clamp + 12), out[:, :, 2])

    fg = out[:, :, 3] > 0
    p_fg = np.pad(fg.astype(np.uint8), 1, mode="constant", constant_values=0)
    nbrs = (
        p_fg[:-2, :-2] + p_fg[:-2, 1:-1] + p_fg[:-2, 2:]
        + p_fg[1:-1, :-2] + p_fg[1:-1, 2:]
        + p_fg[2:, :-2] + p_fg[2:, 1:-1] + p_fg[2:, 2:]
    )
    out[fg & (nbrs <= 1), :] = 0

    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")


def split_strip_into_frames(rgba: Image.Image, expected_n: int) -> list[tuple[Image.Image, tuple[int, int, int, int]]]:
    alpha = np.array(rgba.getchannel("A"))
    h, w = alpha.shape
    col_has_px = (alpha > 16).any(axis=0)

    segs: list[tuple[int, int]] = []
    in_seg = False
    start = 0
    for x in range(w):
        if col_has_px[x] and not in_seg:
            in_seg = True
            start = x
        elif not col_has_px[x] and in_seg:
            in_seg = False
            if x - start >= 8:
                segs.append((start, x))
    if in_seg and w - start >= 8:
        segs.append((start, w))

    merged: list[tuple[int, int]] = []
    for s0, s1 in segs:
        if merged and s0 - merged[-1][1] < 6:
            merged[-1] = (merged[-1][0], s1)
        else:
            merged.append((s0, s1))

    if len(merged) == expected_n:
        boxes = merged
    else:
        print(f"  [warn] found {len(merged)} segments vs expected {expected_n}; using slot-refined split")
        col_density = (alpha > 16).sum(axis=0)
        slot_w = w / expected_n
        cuts = [0]
        for i in range(1, expected_n):
            center = int(round(i * slot_w))
            lo = max(cuts[-1] + 10, int(round(center - slot_w * 0.28)))
            hi = min(w - 10, int(round(center + slot_w * 0.28)))
            best_x = lo + int(np.argmin(col_density[lo:hi]))
            cuts.append(best_x)
        cuts.append(w)
        boxes = [(cuts[i], cuts[i + 1]) for i in range(expected_n)]

    results = []
    for x0, x1 in boxes:
        sub = rgba.crop((x0, 0, x1, h))
        bbox = sub.getbbox()
        if bbox is None:
            results.append((Image.new("RGBA", (1, 1), (0, 0, 0, 0)), (x0, 0, x0 + 1, 1)))
        else:
            bx0, by0, bx1, by1 = bbox
            crop = sub.crop(bbox)
            results.append((crop, (x0 + bx0, by0, x0 + bx1, by1)))
    return results


def sample_to_logical_pixel_grid(sprite: Image.Image, target_w: int, target_h: int) -> Image.Image:
    arr = np.array(sprite.convert("RGBA"))
    sh, sw, _ = arr.shape
    out = np.zeros((target_h, target_w, 4), dtype=np.uint8)

    cell_h = sh / target_h
    cell_w = sw / target_w

    for gy in range(target_h):
        y0 = max(0, int(np.floor((gy + 0.18) * cell_h)))
        y1 = min(sh, max(y0 + 1, int(np.ceil((gy + 0.82) * cell_h))))
        for gx in range(target_w):
            x0 = max(0, int(np.floor((gx + 0.18) * cell_w)))
            x1 = min(sw, max(x0 + 1, int(np.ceil((gx + 0.82) * cell_w))))
            patch = arr[y0:y1, x0:x1]
            alpha = patch[:, :, 3]
            opaque_mask = alpha >= 128
            if opaque_mask.mean() >= 0.42:
                rgb_vals = patch[opaque_mask][:, :3]
                med = np.median(rgb_vals, axis=0)
                out[gy, gx, 0:3] = np.clip(np.round(med), 0, 255).astype(np.uint8)
                out[gy, gx, 3] = 255

    fg = out[:, :, 3] > 0
    p_fg = np.pad(fg.astype(np.uint8), 1, mode="constant", constant_values=0)
    nbrs = (
        p_fg[:-2, :-2] + p_fg[:-2, 1:-1] + p_fg[:-2, 2:]
        + p_fg[1:-1, :-2] + p_fg[1:-1, 2:]
        + p_fg[2:, :-2] + p_fg[2:, 1:-1] + p_fg[2:, 2:]
    )
    out[fg & (nbrs == 0), :] = 0
    return Image.fromarray(out, mode="RGBA")


def place_logical_frame(
    sprite: Image.Image,
    scale_to_logical: float,
    foot_y_logical: int,
    extra_lift_logical: int = 0,
    max_prop_headroom: int = 2,
) -> Image.Image:
    lw = max(1, int(round(sprite.width * scale_to_logical)))
    lh = max(1, int(round(sprite.height * scale_to_logical)))

    if lw > LOGICAL_W - 2:
        adj = (LOGICAL_W - 2) / lw
        lw = LOGICAL_W - 2
        lh = max(1, int(round(lh * adj)))
    if lh > LOGICAL_H - max_prop_headroom:
        adj = (LOGICAL_H - max_prop_headroom) / lh
        lh = LOGICAL_H - max_prop_headroom
        lw = max(1, int(round(lw * adj)))

    logical_spr = sample_to_logical_pixel_grid(sprite, lw, lh)

    canvas = Image.new("RGBA", (LOGICAL_W, LOGICAL_H), (0, 0, 0, 0))
    left = (LOGICAL_W - lw) // 2
    top = foot_y_logical - lh - extra_lift_logical
    top = max(1, min(LOGICAL_H - lh - 1, top))
    canvas.alpha_composite(logical_spr, (left, top))

    return canvas


def quantize_logical_palette(all_rows: dict[str, list[Image.Image]], max_colors: int) -> dict[str, list[Image.Image]]:
    samples = []
    for frames in all_rows.values():
        for im in frames:
            arr = np.array(im)
            pts = arr[arr[:, :, 3] > 0][:, :3]
            if len(pts):
                samples.append(pts)
    big = np.concatenate(samples, axis=0)
    # Cap sample size for deterministic quick median-cut
    if len(big) > 65536:
        idx = np.linspace(0, len(big) - 1, 65536, dtype=int)
        big = big[idx]
    side = int(math.ceil(math.sqrt(len(big))))
    padded = np.zeros((side * side, 3), dtype=np.uint8)
    padded[: len(big)] = big
    pal_img = Image.fromarray(padded.reshape(side, side, 3), mode="RGB").quantize(
        colors=max_colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )
    palette = pal_img.getpalette()[: max_colors * 3]
    colors = np.array(palette, dtype=np.float32).reshape(-1, 3)

    out_rows: dict[str, list[Image.Image]] = {}
    for state, frames in all_rows.items():
        new_frames = []
        for im in frames:
            arr = np.array(im)
            mask = arr[:, :, 3] > 0
            if mask.any():
                pts = arr[mask][:, :3].astype(np.float32)
                # nearest palette color in chunks
                dists = ((pts[:, None, :] - colors[None, :, :]) ** 2).sum(axis=2)
                nearest = colors[np.argmin(dists, axis=1)].astype(np.uint8)
                arr[mask, 0:3] = nearest
            new_frames.append(Image.fromarray(arr, mode="RGBA"))
        out_rows[state] = new_frames
    return out_rows


def resolve_row_order(cfg: dict) -> list[tuple[str, int, list[int]]]:
    rows = list(BASE_ROWS)
    ext_list = cfg.get("extended_rows", [])
    custom_meta = cfg.get("extended_meta", {})
    for name in ext_list:
        if name not in OPTIONAL_DEFAULTS:
            raise ValueError(f"Unknown v0.4.0 extended row: {name}")
        if name in custom_meta:
            n_f = int(custom_meta[name]["frames"])
            durs = [int(x) for x in custom_meta[name]["frameDurationsMs"]]
        else:
            n_f, durs = OPTIONAL_DEFAULTS[name]
        assert len(durs) == n_f
        assert n_f <= COLS, f"{name} frames ({n_f}) > COLS ({COLS})"
        rows.append((name, n_f, durs))
    return rows


def build_bundle(config_path: Path, install_dir: Path | None = None) -> None:
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    slug = cfg["slug"]
    key_mode = cfg["key_mode"]
    bundle_dir = Path(cfg["bundle_dir"])
    contact_path = Path(cfg["contact_path"])
    gif_path = Path(cfg["gif_path"])
    strips = cfg["strips"]
    target_stand_h = int(cfg.get("target_stand_logical_h", 58))
    foot_baseline_y = int(cfg.get("foot_baseline_logical_y", 67))
    palette_colors = cfg.get("palette_colors", None)
    outline_color = cfg.get("outline_color", None)
    row_overrides = cfg.get("row_stand_scale_overrides", {})

    row_order = resolve_row_order(cfg)
    num_rows = len(row_order)
    sheet_w = COLS * CELL_W
    sheet_h = num_rows * CELL_H
    decoded_bytes = sheet_w * sheet_h * 4
    assert CELL_W <= MAX_CELL and CELL_H <= MAX_CELL
    assert sheet_w <= MAX_SHEET and sheet_h <= MAX_SHEET, f"Sheet {sheet_w}x{sheet_h} exceeds {MAX_SHEET}"
    assert decoded_bytes <= MAX_DECODED_BYTES, f"Decoded {decoded_bytes} bytes > {MAX_DECODED_BYTES}"

    bundle_dir.mkdir(parents=True, exist_ok=True)
    logical_rows: dict[str, list[Image.Image]] = {}

    for state, expected_n, _ in row_order:
        if state == "running-left":
            continue
        src_path = Path(strips[state])
        row_key = cfg.get("row_key_modes", {}).get(state, key_mode)
        print(f"[{slug}] Processing {state} ({expected_n}f) [{row_key}] from {src_path.name}...")
        raw = Image.open(src_path)
        rgba = remove_chroma_floodfill(raw, row_key)
        pieces = split_strip_into_frames(rgba, expected_n)
        heights = [p[0].height for p in pieces]
        widths = [p[0].width for p in pieces]
        print(f"  raw heights={heights}, widths={widths}")

        # Some rows include floating bubbles/sparkles above the head, so allow slight scale override
        row_target_h = int(row_overrides.get(state, target_stand_h))

        if state == "jumping":
            ref_h = float(np.median([pieces[0][0].height, pieces[-1][0].height]))
            scale = row_target_h / ref_h
            ground_y_raw = max(pieces[0][1][3], pieces[-1][1][3])
            cells = []
            for spr, (_, _, _, by1) in pieces:
                lift_raw = max(0, ground_y_raw - by1)
                lift_logical = min(9, int(round(lift_raw * scale * 0.65)))
                cells.append(place_logical_frame(spr, scale, foot_baseline_y, extra_lift_logical=lift_logical))
            logical_rows[state] = cells
        else:
            med_h = float(np.median(heights))
            scale = row_target_h / med_h
            foot_ys = [p[1][3] for p in pieces]
            ground_y_raw = float(np.percentile(foot_ys, 85))
            cells = []
            for spr, (_, _, _, by1) in pieces:
                if state == "running-right":
                    lift_logical = min(3, int(round(max(0.0, ground_y_raw - by1) * scale * 0.5)))
                else:
                    lift_logical = 0
                cells.append(place_logical_frame(spr, scale, foot_baseline_y, extra_lift_logical=lift_logical))
            logical_rows[state] = cells

    logical_rows["running-left"] = [
        frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        for frame in logical_rows["running-right"]
    ]

    if palette_colors is not None:
        print(f"[{slug}] Quantizing shared logical palette to {palette_colors} colors...")
        logical_rows = quantize_logical_palette(logical_rows, int(palette_colors))

    if outline_color is not None:
        oc = tuple(int(v) for v in outline_color)
        print(f"[{slug}] Adding crisp 1px logical outline {oc}...")
        outlined_rows: dict[str, list[Image.Image]] = {}
        for state, frames in logical_rows.items():
            new_frames = []
            for im in frames:
                arr = np.array(im)
                fg = arr[:, :, 3] > 0
                p = np.pad(fg, 1, mode="constant", constant_values=False)
                adj = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
                border = (~fg) & adj
                out = arr.copy()
                out[border] = oc
                new_frames.append(Image.fromarray(out, mode="RGBA"))
            outlined_rows[state] = new_frames
        logical_rows = outlined_rows

    extracted_rows: dict[str, list[Image.Image]] = {
        state: [fr.resize((CELL_W, CELL_H), Image.Resampling.NEAREST) for fr in frames]
        for state, frames in logical_rows.items()
    }

    atlas = Image.new("RGBA", (sheet_w, sheet_h), (0, 0, 0, 0))
    animations_manifest = {}

    for row_idx, (state, n_frames, durations) in enumerate(row_order):
        assert n_frames <= MAX_FRAMES_PER_ANIM
        cells = extracted_rows[state]
        assert len(cells) == n_frames
        for col_idx, cell in enumerate(cells):
            atlas.alpha_composite(cell, (col_idx * CELL_W, row_idx * CELL_H))
        animations_manifest[state] = {
            "row": row_idx,
            "frames": n_frames,
            "frameDurationsMs": durations,
        }

    webp_path = bundle_dir / "spritesheet.webp"
    atlas.save(webp_path, format="WEBP", lossless=True, quality=100, method=6)

    pet_json = {
        "id": cfg["pet_id"],
        "displayName": cfg["display_name"],
        "description": cfg["description"],
        "spritesheetPath": "spritesheet.webp",
        "frame": {"width": CELL_W, "height": CELL_H},
        "fps": 8,
        "defaultAnimation": "idle",
        "animations": animations_manifest,
    }
    pet_json_text = json.dumps(pet_json, ensure_ascii=False, indent=2) + "\n"
    pet_json_bytes = pet_json_text.encode("utf-8")
    assert len(pet_json_bytes) <= MAX_PET_JSON_BYTES
    (bundle_dir / "pet.json").write_bytes(pet_json_bytes)

    # Strict validation against v0.4.0 PetAssetLoader rules
    for entry in bundle_dir.iterdir():
        assert not entry.is_symlink(), f"Symlink forbidden: {entry}"
    img_check = Image.open(webp_path)
    w, h = img_check.size
    assert (w, h) == (sheet_w, sheet_h)
    for state, anim in animations_manifest.items():
        for c in range(anim["frames"], COLS):
            box = (c * CELL_W, anim["row"] * CELL_H, (c + 1) * CELL_W, (anim["row"] + 1) * CELL_H)
            assert img_check.crop(box).getbbox() is None, f"Trailing cell not empty: {state} col {c}"

    # Dark QA contact sheet
    label_w = 200
    sheet = Image.new("RGBA", (label_w + sheet_w, sheet_h), (30, 32, 40, 255))
    draw = ImageDraw.Draw(sheet)
    foot_y_px = foot_baseline_y * SCALE_INT
    for r in range(num_rows):
        for c in range(COLS):
            bg_col = (38, 41, 52, 255) if (r + c) % 2 == 0 else (28, 30, 38, 255)
            x0, y0 = label_w + c * CELL_W, r * CELL_H
            draw.rectangle([x0, y0, x0 + CELL_W - 1, y0 + CELL_H - 1], fill=bg_col)
            draw.line([(x0, y0 + foot_y_px), (x0 + CELL_W, y0 + foot_y_px)], fill=(70, 75, 95, 255), width=1)
        state_name, n_frames, _ = row_order[r]
        draw.text((14, r * CELL_H + 86), f"Row {r}\n{state_name}\n({n_frames}f)", fill=(235, 238, 245, 255))
    sheet.alpha_composite(atlas, (label_w, 0))
    contact_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(contact_path)

    # Animated GIF showcase grid
    grid_cols = 5 if num_rows > 16 else (4 if num_rows > 9 else 3)
    grid_rows = int(math.ceil(num_rows / grid_cols))
    tile_w, tile_h = 216, 248
    gif_frames = []
    for tick in range(24):
        canvas = Image.new("RGBA", (grid_cols * tile_w, grid_rows * tile_h), (26, 28, 36, 255))
        d = ImageDraw.Draw(canvas)
        for idx, (state_name, n_frames, _) in enumerate(row_order):
            gr, gc = divmod(idx, grid_cols)
            tx, ty = gc * tile_w, gr * tile_h
            d.rounded_rectangle(
                [tx + 6, ty + 6, tx + tile_w - 6, ty + tile_h - 6],
                radius=12,
                fill=(38, 41, 52, 255),
                outline=(68, 73, 92, 255),
                width=1,
            )
            d.text((tx + 16, ty + 13), f"{idx}. {state_name}", fill=(225, 230, 242, 255))
            frame_img = extracted_rows[state_name][tick % n_frames]
            canvas.alpha_composite(frame_img, (tx + (tile_w - CELL_W) // 2, ty + 30))
        gif_frames.append(canvas.convert("P", palette=Image.Palette.ADAPTIVE, colors=255))

    gif_path.parent.mkdir(parents=True, exist_ok=True)
    gif_frames[0].save(
        gif_path,
        save_all=True,
        append_images=gif_frames[1:],
        duration=150,
        loop=0,
        optimize=True,
    )

    if install_dir is not None:
        install_dir.mkdir(parents=True, exist_ok=True)
        dst = install_dir / bundle_dir.name
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(bundle_dir, dst)
        print(
            f"[{slug}] DONE! {sheet_w}x{sheet_h} ({decoded_bytes / (1024*1024):.2f} MiB RGBA), "
            f"webp={webp_path.stat().st_size/1024:.1f}KB, pet.json={len(pet_json_bytes)}B, copied to {dst}"
        )
    else:
        print(
            f"[{slug}] DONE! {sheet_w}x{sheet_h} ({decoded_bytes / (1024*1024):.2f} MiB RGBA), "
            f"webp={webp_path.stat().st_size/1024:.1f}KB, pet.json={len(pet_json_bytes)}B, built at {bundle_dir}"
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Build a v0.4.0 crisp-retro (64x70 x 3x) .codex-pet bundle.")
    p.add_argument("config", type=Path, help="Path to character config JSON")
    p.add_argument(
        "--install-dir",
        type=Path,
        default=None,
        help="Optional output directory to copy the finished .codex-pet bundle into",
    )
    args = p.parse_args()
    build_bundle(args.config, install_dir=args.install_dir)
