# mygo-mujica-daily-pets

[English](./README.md) | 简体中文

一套面向 Codex / Orca 桌面宠物界面的 **MyGO!!!!! & Ave Mujica 日常私服风 16-bit 复古像素桌宠合集**（`.codex-pet` 格式），现已收录全员 **10 位成员**（含新增的三角初华 Uika）。

> **非官方同人二创声明**：本项目为非商业粉丝向像素桌宠作品，人物原型及版权归属 *BanG Dream! Project / Bushiroad*，与官方及 Orca / Codex 无从属关系。

<p align="center">
  <img src="./assets/previews/all10_v04_family_portrait.png" alt="MyGO!!!!! & Ave Mujica v0.4.0 全员 10 位像素桌宠全家福" width="760" />
</p>

<p align="center">
  <img src="./assets/previews/all10_v04_pets_showcase.gif" alt="MyGO & Ave Mujica v0.4.0 全员 10 位像素桌宠动态预览" width="760" />
</p>

## v0.4.0 成员一览（共 10 位 · 19 组动作）

每套 `v0.4.0` 宠物包均为 `1536×3990` 无损透明 RGBA WebP 图集（`8×19` 网格、`192×210` 单元格；先在 `64×70` 逻辑点阵锁定 `56+1` 色盘并消除半透明噪点，再 `3×` 最邻近整数放大，RGBA 解码 `23.38 MiB`），包含 **19 组动作（共 113 帧）**：

- **基础 9 行**：`idle`（待机）、`running-right`（右跑）、`running-left`（左跑）、`waving`（挥手）、`jumping`（跳跃）、`failed`（失落/叹气）、`waiting`（等待）、`running`（工作中）、`review`（验收完成）
- **扩展 10 行**：`thinking`（思索）、`reading`（阅读）、`coding`（编码）、`searching`（搜索）、`compacting`（整理）、`asking`（提问期待）、`proud`（得意闪星）、`handoff`（交接递信）、`dispatch`（派活）、`worker_done`（完工交差）

| 乐队 | 角色 | `running`（工作中） | `review`（验收/完成） | v0.4.0 宠物包 | 19 动作预览 |
| --- | --- | --- | --- | --- | --- |
| **MyGO!!!!!** | **长崎素世 / Soyo** | 记笔记忙碌 | 端青瓷红茶杯 | [`soyo-v04-pixel.codex-pet`](./pets/soyo-v04-pixel.codex-pet) | <img src="./assets/previews/soyo_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **高松灯 / Tomori** | 写歌词本忙碌 | 捧小石头开心验收 | [`tomori-v04-pixel.codex-pet`](./pets/tomori-v04-pixel.codex-pet) | <img src="./assets/previews/tomori_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **千早爱音 / Anon** | 刷粉手机忙碌 | 眨眼比耶验收 | [`anon-v04-pixel.codex-pet`](./pets/anon-v04-pixel.codex-pet) | <img src="./assets/previews/anon_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **要乐奈 / Rana** | 弹电吉他忙碌 | 吃抹茶芭菲验收（品红抠底保绿） | [`rana-v04-pixel.codex-pet`](./pets/rana-v04-pixel.codex-pet) | <img src="./assets/previews/rana_v04_19states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **椎名立希 / Taki** | 敲双鼓棒忙碌 | 酷飒点头验收 | [`taki-v04-pixel.codex-pet`](./pets/taki-v04-pixel.codex-pet) | <img src="./assets/previews/taki_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **丰川祥子 / Sakiko** | 弹便携键盘忙碌 | 端庄颔首验收 | [`sakiko-v04-pixel.codex-pet`](./pets/sakiko-v04-pixel.codex-pet) | <img src="./assets/previews/sakiko_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **若叶睦 / Mutsumi** | 弹木吉他忙碌 | 吃小黄瓜验收（品红抠底保绿） | [`mutsumi-v04-pixel.codex-pet`](./pets/mutsumi-v04-pixel.codex-pet) | <img src="./assets/previews/mutsumi_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **八幡海铃 / Umiri** | 点平板清单忙碌 | 沉稳点赞验收 | [`umiri-v04-pixel.codex-pet`](./pets/umiri-v04-pixel.codex-pet) | <img src="./assets/previews/umiri_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **祐天寺若麦 / Nyamu** | 拿手机直播跟拍忙碌 | wink 比心验收 | [`nyamu-v04-pixel.codex-pet`](./pets/nyamu-v04-pixel.codex-pet) | <img src="./assets/previews/nyamu_v04_19states_preview.gif" width="160" /> |
| **Ave Mujica** | **三角初华 / Uika** | 弹木吉他/哼歌忙碌 | 望星空微笑验收 | [`uika-v04-pixel.codex-pet`](./pets/uika-v04-pixel.codex-pet) | <img src="./assets/previews/uika_v04_19states_preview.gif" width="160" /> |

## 安装使用

1. Clone 或下载本仓库（也可按需取用 `pets/` 下任意 `.codex-pet` 文件夹）。
2. 打开 Orca（或兼容 `.codex-pet` 规范的桌面宠物界面），选择导入本地宠物包并指向对应的 `*.codex-pet` 目录（目录内含 `pet.json` 与 `spritesheet.webp`）即可启用。使用 `orca-pet-stage` 时，也可将宠物包放入 `~/.config/orca-pet-stage/pets/` 后点击侧栏「刷新」热加载。

## 像素打包脚本（`scripts/`）

### v0.4.0 打包器（`64×70` 逻辑点阵 × `3×`，最多 19 行）

使用 [`scripts/build_pet_v04.py`](./scripts/build_pet_v04.py) 可按同样规格制作自定义 `.codex-pet` 桌宠：

- 支持纯绿幕（`#00FF00`）与纯品红幕（`#FF00FF`）双通道洪泛抠图与边缘溢色消除（保绿角色使用 `magenta` 模式）；
- 锁定 `64×70` 逻辑点阵（`56+1` 色盘 + 可选 1px 深色描边）、对齐共享脚底基准线后 `3×` 最邻近放大至 `192×210`；
- 内置 `PetAssetLoader` 安全上限校验（`MAX_CELL=1024`、`MAX_SHEET=4096`、`MAX_DECODED_BYTES=32 MiB`、`MAX_PET_JSON_BYTES=256 KB`、`MAX_FRAMES_PER_ANIM=256`），自动输出无损 `spritesheet.webp`、`pet.json`、深色验收图与动态预览 GIF。

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_v04.py scripts/example_config_v04.json
```

配置字段参考 [`scripts/example_config_v04.json`](./scripts/example_config_v04.json)。

### 旧版经典打包器（`48×52` 逻辑点阵 × `4×`，9 行）

原有 9 动作经典管线仍保留在 [`scripts/build_pet_generic.py`](./scripts/build_pet_generic.py) 与 [`scripts/example_config.json`](./scripts/example_config.json)：

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_generic.py path/to/config.json --install-dir ./out
```

## 旧版经典合集（9 只 · 9 动作）

原有的 9 套 `48×52`（`4×` 至 `192×208`、`1536×1872`、57 帧）旧版包已完整保留，未被覆盖。

<details>
<summary>展开查看旧版 9 动作宠物包与预览</summary>

<p align="center">
  <img src="./assets/previews/all9_band_retro_pets_showcase.gif" alt="MyGO & Ave Mujica 旧版 9 只复古像素桌宠预览" width="760" />
</p>

| 乐队 | 角色 | 旧版宠物包 | 预览 |
| --- | --- | --- | --- |
| **MyGO!!!!!** | **长崎素世 / Soyo** | [`soyo-retro-pixel-v2.codex-pet`](./pets/soyo-retro-pixel-v2.codex-pet) | <img src="./assets/previews/soyo_retro_v2_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **高松灯 / Tomori** | [`tomori-retro-pixel.codex-pet`](./pets/tomori-retro-pixel.codex-pet) | <img src="./assets/previews/tomori_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **千早爱音 / Anon** | [`anon-retro-pixel.codex-pet`](./pets/anon-retro-pixel.codex-pet) | <img src="./assets/previews/anon_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **要乐奈 / Rana** | [`rana-retro-pixel.codex-pet`](./pets/rana-retro-pixel.codex-pet) | <img src="./assets/previews/rana_retro_9states_preview.gif" width="140" /> |
| **MyGO!!!!!** | **椎名立希 / Taki** | [`taki-retro-pixel.codex-pet`](./pets/taki-retro-pixel.codex-pet) | <img src="./assets/previews/taki_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **丰川祥子 / Sakiko** | [`sakiko-retro-pixel.codex-pet`](./pets/sakiko-retro-pixel.codex-pet) | <img src="./assets/previews/sakiko_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **若叶睦 / Mutsumi** | [`mutsumi-retro-pixel.codex-pet`](./pets/mutsumi-retro-pixel.codex-pet) | <img src="./assets/previews/mutsumi_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **八幡海铃 / Umiri** | [`umiri-retro-pixel.codex-pet`](./pets/umiri-retro-pixel.codex-pet) | <img src="./assets/previews/umiri_retro_9states_preview.gif" width="140" /> |
| **Ave Mujica** | **祐天寺若麦 / Nyamu** | [`nyamu-retro-pixel.codex-pet`](./pets/nyamu-retro-pixel.codex-pet) | <img src="./assets/previews/nyamu_retro_9states_preview.gif" width="140" /> |

</details>

## 开源协议

- **代码与打包脚本**（`scripts/` 与文档）：采用 [MIT License](./LICENSE)
- **同人像素素材与预览图**（`pets/` 与 `assets/`）：采用 [CC BY-NC 4.0](./ASSETS-LICENSE.md)（仅限非商业署名分享与二创）
