# mygo-mujica-daily-pets

English | [简体中文](./README.zh-CN.md)

Retro 16-bit pixel desktop pets (`.codex-pet` bundles) featuring **10 members** from *BanG Dream! It's MyGO!!!!!* and *Ave Mujica* in casual daily outfits, crafted for Codex / Orca desktop pet overlays.

> **Unofficial Fan Art**: Non-commercial fan-made pixel sprites. All characters belong to *BanG Dream! Project / Bushiroad*.

<p align="center">
  <img src="./assets/previews/all10_v04_family_portrait.png" alt="MyGO!!!!! & Ave Mujica v0.4.0 Pixel Pets Family Portrait (10/10)" width="760" />
</p>

<p align="center">
  <img src="./assets/previews/all10_v04_pets_showcase.gif" alt="All 10 MyGO & Ave Mujica v0.4.0 Pixel Pets Showcase" width="760" />
</p>

## v0.4.0 Lineup (10 Pets · 19 States)

Each `v0.4.0` bundle ships a `1536×3990` lossless RGBA WebP atlas (`8×19` grid at `192×210` px, quantized on a `64×70` logical pixel grid with a `56+1` color palette, `0` semi-transparent pixels, `3×` nearest-neighbor upscale, `23.38 MiB` decoded RGBA) with **19 animation states (113 frames total)**:

- **Base 9 rows**: `idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, `review`
- **Extended 10 rows**: `thinking`, `reading`, `coding`, `searching`, `compacting`, `asking`, `proud`, `handoff`, `dispatch`, `worker_done`

| Group | Member | `running` (Work) | `review` (Done) | v0.4.0 Bundle | 19-State Preview |
| --- | --- | --- | --- | --- | --- |
| **MyGO!!!!!** | **Nagasaki Soyo (长崎素世)** | Notebook notes | Porcelain teacup | [`soyo-v04-pixel.codex-pet`](./pets/soyo-v04-pixel.codex-pet) | <img src="./assets/previews/soyo_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Takamatsu Tomori (高松灯)** | Lyric notebook | Smooth pebble | [`tomori-v04-pixel.codex-pet`](./pets/tomori-v04-pixel.codex-pet) | <img src="./assets/previews/tomori_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Chihaya Anon (千早爱音)** | Pink star phone | Selfie wink & peace | [`anon-v04-pixel.codex-pet`](./pets/anon-v04-pixel.codex-pet) | <img src="./assets/previews/anon_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Kaname Rana (要乐奈)** | Electric guitar | Matcha parfait (`magenta` key) | [`rana-v04-pixel.codex-pet`](./pets/rana-v04-pixel.codex-pet) | <img src="./assets/previews/rana_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **Shiina Taki (椎名立希)** | Dual drumsticks | Tsundere drumstick nod | [`taki-v04-pixel.codex-pet`](./pets/taki-v04-pixel.codex-pet) | <img src="./assets/previews/taki_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **Togawa Sakiko (丰川祥子)** | Mini keyboard | Poised nod | [`sakiko-v04-pixel.codex-pet`](./pets/sakiko-v04-pixel.codex-pet) | <img src="./assets/previews/sakiko_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **Wakaba Mutsumi (若叶睦)** | Acoustic guitar | Deadpan cucumber (`magenta` key) | [`mutsumi-v04-pixel.codex-pet`](./pets/mutsumi-v04-pixel.codex-pet) | <img src="./assets/previews/mutsumi_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **Yahata Umiri (八幡海铃)** | Ops mini-tablet | Calm thumbs-up | [`umiri-v04-pixel.codex-pet`](./pets/umiri-v04-pixel.codex-pet) | <img src="./assets/previews/umiri_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **Yutenji Nyamu (祐天寺若麦)** | Phone livestream | Wink & finger heart | [`nyamu-v04-pixel.codex-pet`](./pets/nyamu-v04-pixel.codex-pet) | <img src="./assets/previews/nyamu_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **Misumi Uika (三角初华)** | Acoustic guitar / humming | Starry smile | [`uika-v04-pixel.codex-pet`](./pets/uika-v04-pixel.codex-pet) | <img src="./assets/previews/uika_v04_19states_preview.gif" width="160" /> |

## Quick Install

1. Clone or download this repository (or download any `pets/*.codex-pet` folder).
2. In Orca (or a compatible `.codex-pet` viewer), open the Desktop Pet picker, choose **Import Pet**, and select the desired `*.codex-pet` folder (each folder contains `pet.json` and `spritesheet.webp`). For `orca-pet-stage`, you can also copy bundles into `~/.config/orca-pet-stage/pets/` and click **Refresh**.

## Pixel Pipeline Builders (`scripts/`)

### v0.4.0 Builder (`64×70` logical × `3×`, up to 19 rows)

Build your own `v0.4.0` `.codex-pet` bundles with [`scripts/build_pet_v04.py`](./scripts/build_pet_v04.py):

- Supports `#00FF00` (`green`) and `#FF00FF` (`magenta`) flood-fill chroma keying with edge despill (preserving green palettes on characters like Rana and Mutsumi).
- Quantizes frames onto a `64×70` logical grid (`56+1` palette + optional 1px outline), anchors feet to a shared baseline, and upscales `3×` nearest-neighbor to `192×210`.
- Enforces `PetAssetLoader` safety caps (`MAX_CELL=1024`, `MAX_SHEET=4096`, `MAX_DECODED_BYTES=32 MiB`, `MAX_PET_JSON_BYTES=256 KB`, `MAX_FRAMES_PER_ANIM=256`) and outputs lossless `spritesheet.webp`, `pet.json`, dark QA contact sheet, and animated GIF preview.

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_v04.py scripts/example_config_v04.json
```

See [`scripts/example_config_v04.json`](./scripts/example_config_v04.json) for the `v0.4.0` config schema.

### Classic v2 Builder (`48×52` logical × `4×`, 9 rows)

The original 9-state pipeline remains available via [`scripts/build_pet_generic.py`](./scripts/build_pet_generic.py) and [`scripts/example_config.json`](./scripts/example_config.json):

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_generic.py path/to/config.json --install-dir ./out
```

## Legacy Classic Lineup (9 Pets · 9 States)

The original `48×52` (`4×` to `192×208`, `1536×1872`, 57 frames) bundles are kept alongside `v0.4.0` without overwriting.

<details>
<summary>Show legacy 9-state classic bundles & previews</summary>

<p align="center">
  <img src="./assets/previews/all9_band_retro_pets_showcase.gif" alt="All 9 Classic MyGO & Ave Mujica Retro Pixel Pets" width="760" />
</p>

| Group | Member | Classic Bundle | Preview |
| --- | --- | --- | --- |
| **MyGO!!!!!** | **Nagasaki Soyo** | [`soyo-retro-pixel-v2.codex-pet`](./pets/soyo-retro-pixel-v2.codex-pet) | <img src="./assets/previews/soyo_retro_v2_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **Takamatsu Tomori** | [`tomori-retro-pixel.codex-pet`](./pets/tomori-retro-pixel.codex-pet) | <img src="./assets/previews/tomori_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **Chihaya Anon** | [`anon-retro-pixel.codex-pet`](./pets/anon-retro-pixel.codex-pet) | <img src="./assets/previews/anon_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **Kaname Rana** | [`rana-retro-pixel.codex-pet`](./pets/rana-retro-pixel.codex-pet) | <img src="./assets/previews/rana_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **Shiina Taki** | [`taki-retro-pixel.codex-pet`](./pets/taki-retro-pixel.codex-pet) | <img src="./assets/previews/taki_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **Togawa Sakiko** | [`sakiko-retro-pixel.codex-pet`](./pets/sakiko-retro-pixel.codex-pet) | <img src="./assets/previews/sakiko_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **Wakaba Mutsumi** | [`mutsumi-retro-pixel.codex-pet`](./pets/mutsumi-retro-pixel.codex-pet) | <img src="./assets/previews/mutsumi_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **Yahata Umiri** | [`umiri-retro-pixel.codex-pet`](./pets/umiri-retro-pixel.codex-pet) | <img src="./assets/previews/umiri_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **Yutenji Nyamu** | [`nyamu-retro-pixel.codex-pet`](./pets/nyamu-retro-pixel.codex-pet) | <img src="./assets/previews/nyamu_retro_9states_preview.gif" width="140" /> |

</details>

## License

- **Code & Scripts** (`scripts/`, docs): [MIT License](./LICENSE)
- **Fan-Art Pet Assets & Previews** (`pets/`, `assets/`): [CC BY-NC 4.0](./ASSETS-LICENSE.md) (non-commercial fan art)
