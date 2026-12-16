# mygo-mujica-daily-pets

[English](./README.md) | 简体中文

一套面向 Codex / Orca 桌面宠物界面的 **MyGO!!!!! & Ave Mujica 日常私服风 16-bit 复古像素桌宠合集**（`.codex-pet` 格式），共收录 9 位成员。

> **非官方同人二创声明**：本项目为非商业粉丝向像素桌宠作品，人物原型及版权归属 *BanG Dream! Project / Bushiroad*，与官方及 Orca / Codex 无从属关系。

<p align="center">
  <img src="./assets/previews/all9_band_retro_pets_showcase.gif" alt="MyGO & Ave Mujica 全员 9 只复古像素桌宠预览" width="760" />
</p>

## 成员一览（共 9 只）

每套宠物包均为 `1536×1872` 无损透明 RGBA WebP 图集（`8×9` 网格、`192×208` 单元格；先在 `48×52` 逻辑像素网格采样锁定点阵，再 `4×` 最邻近整数放大），均包含 **9 组完整动作（共 57 帧）**：`idle`（待机）、`running-right`（右跑）、`running-left`（左跑）、`waving`（挥手）、`jumping`（跳跃）、`failed`（失落/叹气）、`waiting`（等待）、`running`（工作中）、`review`（验收完成）。

| 乐队 | 角色 | `running`（工作中） | `review`（验收/完成） | 宠物包目录 | 9 动作预览 |
| --- | --- | --- | --- | --- | --- |
| **MyGO!!!!!** | **长崎素世 / Soyo** | 记笔记忙碌 | 端青瓷红茶杯 | [`soyo-retro-pixel-v2.codex-pet`](./pets/soyo-retro-pixel-v2.codex-pet) | <img src="./assets/previews/soyo_retro_v2_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **高松灯 / Tomori** | 认真写歌词本 | 捧光滑小石头 | [`tomori-retro-pixel.codex-pet`](./pets/tomori-retro-pixel.codex-pet) | <img src="./assets/previews/tomori_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **千早爱音 / Anon** | 刷粉色星星手机 | 举手机眨眼比耶 | [`anon-retro-pixel.codex-pet`](./pets/anon-retro-pixel.codex-pet) | <img src="./assets/previews/anon_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **要乐奈 / Rana** | 抱电吉他弹奏 | 大口吃抹茶芭菲 | [`rana-retro-pixel.codex-pet`](./pets/rana-retro-pixel.codex-pet) | <img src="./assets/previews/rana_retro_9states_preview.gif" width="160" /> |
| **MyGO!!!!!** | **椎名立希 / Taki** | 敲双鼓棒打节拍 | 拿鼓棒傲娇点头 | [`taki-retro-pixel.codex-pet`](./pets/taki-retro-pixel.codex-pet) | <img src="./assets/previews/taki_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **丰川祥子 / Sakiko** | 弹迷你键盘作曲 | 优雅微笑点头 | [`sakiko-retro-pixel.codex-pet`](./pets/sakiko-retro-pixel.codex-pet) | <img src="./assets/previews/sakiko_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **若叶睦 / Mutsumi** | 抱原木吉他轻拨 | 面无表情啃小黄瓜 | [`mutsumi-retro-pixel.codex-pet`](./pets/mutsumi-retro-pixel.codex-pet) | <img src="./assets/previews/mutsumi_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **八幡海铃 / Umiri** | 拿黑色平板巡检 | 单手比赞淡定点头 | [`umiri-retro-pixel.codex-pet`](./pets/umiri-retro-pixel.codex-pet) | <img src="./assets/previews/umiri_retro_9states_preview.gif" width="160" /> |
| **Ave Mujica** | **祐天寺若麦 / Nyamu** | 举白色手机录视频 | 自信眨眼比手势 | [`nyamu-retro-pixel.codex-pet`](./pets/nyamu-retro-pixel.codex-pet) | <img src="./assets/previews/nyamu_retro_9states_preview.gif" width="160" /> |

## 安装使用

1. Clone 或下载本仓库（也可按需取用 `pets/` 下任意 `.codex-pet` 文件夹）。
2. 打开 Orca（或兼容 `.codex-pet` 规范的桌面宠物界面），选择导入本地宠物包并指向对应的 `*.codex-pet` 目录（目录内含 `pet.json` 与 `spritesheet.webp`）即可启用。

## 复古像素打包脚本（`scripts/`）

如果想按同样的 `48×52` 真点阵规范制作自己的 `.codex-pet` 桌宠，可直接使用随仓提供的 [`scripts/build_pet_generic.py`](./scripts/build_pet_generic.py)：

- 支持纯绿幕（`#00FF00`）与纯品红幕（`#FF00FF`）双通道洪泛抠图与边缘溢色消除（保绿角色用 `magenta` 模式不伤发色/抹茶/黄瓜）；
- 自动按动作条切分各帧、对齐共享脚底基准线、核心中位采样锁定 `48×52` 逻辑像素网格后 `4×` 最邻近放大；
- 自动校验空槽位并输出 `spritesheet.webp`、`pet.json`、深色验收图与 `3×3` 动态预览 GIF。

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_pet_generic.py path/to/config.json --install-dir ./out
```

配置字段参考 [`scripts/example_config.json`](./scripts/example_config.json)。

## 开源协议

- **代码与打包脚本**（`scripts/` 与文档）：采用 [MIT License](./LICENSE)
- **同人像素素材与预览图**（`pets/` 与 `assets/`）：采用 [CC BY-NC 4.0](./ASSETS-LICENSE.md)（仅限非商业署名分享与二创）
