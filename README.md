# mygo-mujica-daily-pets

English | [简体中文](./README.zh-CN.md)

Retro 16-bit pixel desktop pets (`.codex-pet` bundles) featuring **9 members** from *BanG Dream! It's MyGO!!!!!* and *Ave Mujica* in casual daily outfits, crafted for Codex / Orca desktop pet overlays.

> **Unofficial Fan Art**: Non-commercial fan-made pixel sprites. All characters belong to *BanG Dream! Project / Bushiroad*.

<p align="center">
  <img src="./assets/previews/all9_band_retro_pets_showcase.gif" alt="All 9 MyGO & Ave Mujica Retro Pixel Pets" width="760" />
</p>

## Lineup (9 Pets)

Each bundle contains a `1536×1872` lossless RGBA WebP atlas (`8×9` cells at `192×208` px, quantized on a crisp `48×52` logical pixel grid and upscaled `4×` nearest-neighbor) with **9 animation states (57 frames total)**: `idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, and `review`.

| Group | Member | `running` (Work) | `review` (Done) | Bundle | Preview |
| --- | --- | --- | --- | --- | --- |
| **MyGO!!!!!** | **Nagasaki Soyo (长崎素世)** | Notebook notes | Porcelain teacup | [`soyo-retro-pixel-v2.codex-pet`](./pets/soyo-retro-pixel-v2.codex-pet) | <img src="./assets/previews/soyo_retro_v2_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Takamatsu Tomori (高松灯)** | Lyric notebook | Smooth pebble | [`tomori-retro-pixel.codex-pet`](./pets/tomori-retro-pixel.codex-pet) | <img src="./assets/previews/tomori_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Chihaya Anon (千早爱音)** | Pink star phone | Selfie wink & peace | [`anon-retro-pixel.codex-pet`](./pets/anon-retro-pixel.codex-pet) | <img src="./assets/previews/anon_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Kaname Rana (要乐奈)** | Electric guitar | Matcha parfait | [`rana-retro-pixel.codex-pet`](./pets/rana-retro-pixel.codex-pet) | <img src="./assets/previews/rana_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Shiina Taki (椎名立希)** | Dual drumsticks | Tsundere drumstick nod | [`taki-retro-pixel.codex-pet`](./pets/taki-retro-pixel.codex-pet) | <img src="./assets/previews/taki_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **Togawa Sakiko (丰川祥子)** | Mini keyboard | Poised nod | [`sakiko-retro-pixel.codex-pet`](./pets/sakiko-retro-pixel.codex-pet) | <img src="./assets/previews/sakiko_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **Wakaba Mutsumi (若叶睦)** | Acoustic guitar | Deadpan cucumber | [`mutsumi-retro-pixel.codex-pet`](./pets/mutsumi-retro-pixel.codex-pet) | <img src="./assets/previews/mutsumi_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **Yahata Umiri (八幡海铃)** | Ops mini-tablet | Calm thumbs-up | [`umiri-retro-pixel.codex-pet`](./pets/umiri-retro-pixel.codex-pet) | <img src="./assets/previews/umiri_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **Yutenji Nyamu (祐天寺若麦)** | White phone vlog | Confident wink | [`nyamu-retro-pixel.codex-pet`](./pets/nyamu-retro-pixel.codex-pet) | <img src="./assets/previews/nyamu_retro_9states_preview.gif" width="160" /> |

## Quick Install

1. Clone or download this repository (or download any `pets/*.codex-pet` folder).
2. In Orca (or a compatible `.codex-pet` viewer), open the Desktop Pet picker, choose **Import Pet**, and select the desired `*.codex-pet` folder (each folder contains `pet.json` and `spritesheet.webp`).

## Pixel Pipeline Builder (`scripts/`)

Want to build your own `48×52` true-grid retro `.codex-pet` sprite sheets from chroma-keyed animation strips?

- Supports both `#00FF00` (`green`) and `#FF00FF` (`magenta`) backgrounds (useful for green-themed characters like Rana or Mutsumi) with flood-fill + edge despill.
- Quantizes frames onto a `48×52` logical pixel grid using core median sampling, anchors feet to a shared baseline (`y = 50`), and upscales `4×` nearest-neighbor to `192×208`.
- Generates lossless `spritesheet.webp`, `pet.json`, dark QA contact sheet, and a `3×3` preview GIF.

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_generic.py path/to/config.json --install-dir ./out
```

See [`scripts/example_config.json`](./scripts/example_config.json) for the input JSON schema.

## License

- **Code & Scripts** (`scripts/`, docs): [MIT License](./LICENSE)
- **Fan-Art Pet Assets & Previews** (`pets/`, `assets/`): [CC BY-NC 4.0](./ASSETS-LICENSE.md) (non-commercial fan art)
