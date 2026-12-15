**简体中文** | [English](cli-and-setup.en.md) · [返回首页](../README.md)

# 环境依赖、手动 CLI 与目录结构

## 环境依赖

| 依赖 | 说明 |
|---|---|
| **macOS** | `pyJianYingDraft` 的草稿加解密库仅支持 Windows；本项目在 macOS 上写明文草稿，由剪映专业版首次打开时自动加密 |
| **剪映专业版 11.6+**（`VideoFusion-macOS`） | 每次从本机 `root_meta_info.json` 与 `Info.plist` 自动读取版本号（已实测至 11.9），升级后无需改代码；建议升级剪映后重跑一次自检 |
| **Python ≥ 3.10 + [uv](https://docs.astral.sh/uv/)** | 各脚本均声明了 PEP 723 内联依赖，通过 `uv run --script` 在首次运行时自动按需安装，无需手动建虚拟环境 |
| **ffmpeg / ffprobe** | 推荐 `brew install ffmpeg`（用于盘点、抽帧、`h264_videotoolbox`、`silencedetect`、`ebur128` 响度测量、`loudnorm` 与 ProRes 4444 渲染） |
| **磁盘空间约 500 MB** | 本地 Whisper 默认 `small` 模型（可用 `--model tiny / base / small / medium / large-v3` 切换），首次转写自动下载 |
| **支持视觉的 Agent Skills 编程助手** | 如 Claude Code、Codex、Antigravity 等，用于读联系表、编排故事脚本并串联本地脚本 |

### 脚本 PEP 723 自动安装的 Python 依赖一览

| 依赖 | 使用脚本 | 用途 |
|---|---|---|
| `pymediainfo` | `probe.py`、`build.py` | 媒体元信息与流探测 |
| `numpy` | `frames.py`、`beatsync.py`、`opening.py`、`training.py` | 图像打分、音频合成与帧渲染 |
| `pillow` | `frames.py`、`opening.py`、`training.py`、`route.py`、`cover.py` | 联系表、动画片头、轨迹叠层与封面排版 |
| `faster-whisper`、`socksio` | `transcribe.py` | 本地离线语音转写（`socksio` 用于走 SOCKS 代理下载模型） |
| `librosa`、`soundfile` | `beatsync.py` | BPM、拍点与能量段落分析 |
| `pyJianYingDraft`（锁定 `aoguai/pyJianYingDraft@69cee12`） | `build.py`、`fx_catalog.py` | 剪映专业版草稿生成与效果目录导出 |

---

## 安装与旧名迁移

### 1. skills CLI（推荐，多 Agent 通用）

```bash
npx skills add siliconhiker/vlog-autocut -g -a claude-code    # Claude Code：~/.claude/skills/
npx skills add siliconhiker/vlog-autocut -g -a codex          # Codex：~/.codex/skills/
npx skills add siliconhiker/vlog-autocut -g -a antigravity    # Antigravity：~/.gemini/antigravity/skills/
```

后续更新直接运行 `npx skills update -g`。skills CLI 只复制 `skills/vlog-autocut/` 技能本体，不包含 `docs/` 里的宣传片和设计文档。

### 2. Claude Code 插件市场（仅 Claude Code）

```text
/plugin marketplace add siliconhiker/vlog-autocut
/plugin install vlog-autocut@vlog-autocut
```

插件方式会克隆整个仓库，并将技能注册为带前缀的 `vlog-autocut:vlog-autocut`。

### 3. `git clone` + 软链（适合二次开发）

```bash
git clone https://github.com/siliconhiker/vlog-autocut.git && cd vlog-autocut
mkdir -p ~/.claude/skills
ln -sfn "$PWD/skills/vlog-autocut" ~/.claude/skills/vlog-autocut
```

使用其他 Agent 时，将目标路径换成对应技能目录（见方式 1）。改动仓库代码立即生效。

> **从旧名 `jianying-autocut` 迁移**：以前用旧名字安装过的用户，请先删除 `~/.claude/skills/jianying-autocut`（或卸载旧的同名插件），再按上面任一方式重新安装。

---

## 手动逐步运行（CLI 流水线）

以下命令按真实依赖顺序排列。先设定变量：

```bash
S=~/.claude/skills/vlog-autocut/scripts   # 按所用 Agent 的技能目录调整
W=~/Videos/my-trip/_autocut               # 默认工作目录：<素材目录>/_autocut
```

### 阶段一：盘点、抽帧、转写与场景理解

```bash
# 1. 盘点素材（时长、分辨率、拍摄时间、静音段、HDR 标记）
uv run --script $S/probe.py ~/Videos/my-trip

# 2. 抽帧判糊并生成联系表（动作密集可加 --every 4）
uv run --script $S/frames.py --work $W

# 3. 本地 Whisper 转写素材语音（--language 默认 zh，英文或混合语言可传 en / auto；--model 默认 small）
uv run --script $S/transcribe.py --work $W --context "两天徒步" --language zh

# [可选 · 自己录旁白时] 转写旁白录音（支持音频或视频文件/目录）并生成编排初稿
uv run --script $S/transcribe.py --work $W --narration ~/Voice/my-trip/ --context "两天徒步" --language zh
uv run --script $S/narrate.py --work $W --draft            # 有独立旁白稿时加 --script $W/narration_script.json

# Agent 看 $W/contact/ 联系表写 $W/scene_notes.json 后，校验并合并生成 footage_brief.md
uv run --script $S/notes.py --work $W

# 记录倒装 / 歪倒 / 坏帧 / 图形素材（全部正常也跑一次标记已查）
uv run --script $S/orient.py --work $W --flip c012 --bad c005@12 --graphic c023
```

### 阶段二：编排、可选片头、卡点与 Markdown 确认

```bash
# Agent 编写 $W/narration_plan.json（格式见 skills/vlog-autocut/references/narration.md）

# [可选 A · 快切开场] Agent 写 $W/opening_plan.json 后：检查 → 1080p 预览 → 4K 登记
uv run --script $S/opening.py --work $W --check
uv run --script $S/opening.py --work $W
uv run --script $S/opening.py --work $W --res 2160 --register

# [可选 B · 训练片头] 写 $W/training.json 后：检查 → 单帧预览 → 1080p → 4K 登记为图形素材
uv run --script $S/training.py --work $W --check
uv run --script $S/training.py --work $W --preview 6
uv run --script $S/training.py --work $W
uv run --script $S/training.py --work $W --res 2160 --register

# [可选 · 卡点 BGM] 对需要卡点的歌分析 BPM 与拍点（编排中写 "beatsync": true）
uv run --script $S/beatsync.py --work $W --song ~/Music/xxx.mp3 --analyze

# 试排（检查每项时长、挑中镜头与未用素材；旁白节奏太赶可加 --pause-ratio 0.8）
uv run --script $S/narrate.py --work $W --dry-run

# 生成/同步 剪辑确认.md（可加 --md-dir 指定 Obsidian/iCloud 目录，用户勾改后再跑一次读回）
uv run --script $S/sync.py --work $W

# 全部确认后正式落地 shots.csv 与 narration_track.json（想先看未确认版可加 --allow-unconfirmed）
uv run --script $S/narrate.py --work $W
```

### 阶段三：前置派生（GPX 叠层 / HDR→SDR）、写草稿与出封面

```bash
# [可选 · GPX 路线轨迹叠层] 必须在 narrate.py 之后、build.py 之前运行（仅横屏；多草稿加 --tag v2）
uv run --script $S/route.py --work $W --check
uv run --script $S/route.py --work $W --preview 8.5
uv run --script $S/route.py --work $W

# [有 iPhone HDR 素材时必跑] 必须在 build.py 之前运行，将成片用到的 HDR 片段转成 SDR 副本
uv run --script $S/sdr.py --work $W --check
uv run --script $S/sdr.py --work $W

# 请先按 ⌘Q 完全退出剪映专业版，再生成原生草稿（重建同名草稿加 --replace）
uv run --script $S/build.py --work $W --name 我的旅行粗剪 \
  --narration $W/narration_track.json \
  --subs $W/subtitles.json \
  --route $W/route_overlay.json

# [可选 · 小红书封面] 普通 vlog 用 cover.py；训练片用 training.py --cover
uv run --script $S/cover.py --work $W --hero c018@3.7 --title 枸杞岛骑行 --sub 因祸得福 --tag Vlog --thumb c027@3.9:祸
uv run --script $S/training.py --work $W --cover c005@4.5

# [可选] 退出剪映后手动刷新草稿首页卡片封面
uv run --script $S/draft_cover.py --work $W --name 我的旅行粗剪
```

---

## 仓库目录结构与全部 24 个脚本

```text
skills/vlog-autocut/                技能本体（npx skills / 插件读取的核心目录）
  SKILL.md                              Agent 入口与主工作流说明
  scripts/                              全部 24 个 Python 脚本（见下表）
  references/                           7 份参考文档：story_plan.md · shoot_plan.md · narration.md · opening.md · training.md · route.md · pitfalls.md
  assets/                               转场 / 特效 / 滤镜 / 动画全量目录（fx_catalog.json）
  vendor/video-script-refs/             收录的 video-script 导演方法文档（MIT）
.claude-plugin/marketplace.json         Claude Code 插件市场清单
docs/                                   双语使用文档、工作流图、Markdown 样例、宣传片、设计规格与实现计划
tests/                                  27 个 pytest 测试文件（./run_tests.sh）
```

### `skills/vlog-autocut/scripts/` 全部 24 个脚本说明

| 分类 | 脚本 | 职责 |
|:--|:--|:--|
| **核心主流程** | `probe.py` | 盘点素材时长、分辨率、拍摄时间、静音段与 HDR 类型，输出 `inventory.csv` 与 `silences.json` |
| | `frames.py` | 按固定间隔 + 场景切换抽关键帧，判糊/曝光并生成 `frames.csv`、缩略图与联系表 |
| | `transcribe.py` | 本地 `faster-whisper` 离线转写素材或旁白录音（过滤幻听、保留词级时间） |
| | `notes.py` | 校验 Agent 写的 `scene_notes.json`，合并语音转写生成 `footage_brief.md` |
| | `orient.py` | 记录倒装（`--flip`）、歪倒不可用（`--unusable`）、坏帧（`--bad`）与图形素材（`--graphic`） |
| | `beatsync.py` | 用 `librosa` 分析 BGM 的 BPM、拍点与能量段落（`--analyze`）；兼容旧流程事后卡点 |
| | `narrate.py` | 统一编排器：处理 `narration_plan.json`（试排、旁白对齐、自动挑镜头、卡点），产出 `shots.csv` 与 `narration_track.json` |
| | `sync.py` | 本地 JSON 与 `拍摄脚本.md` / `旁白稿.md` / `剪辑确认.md` 的双向同步与三方冲突检测 |
| | `build.py` | 写入原生多轨剪映草稿（含版本探测、混音、字幕、说明文字、同框、叠层、效果）并执行读回自检 |
| **可选增强模块** | `opening.py` | 渲染快切开场（节拍表、转场特效、本地合成配乐、标题）并支持 `--register` 登记 |
| | `training.py` | 渲染运动训练动画片头（场地、计划、自动截断 GPX）及 `--cover` 训练专属封面 |
| | `route.py` | 基于 GPX 与 `shots.csv` 渲染 ProRes 4444 透明通道小地图与海拔路标进度条 |
| | `sdr.py` | 检测并将成片使用的 iPhone 10-bit HLG / PQ HDR 素材转码为 8-bit SDR 副本 |
| | `cover.py` | 生成小红书 4:3 / 3:4 通用 vlog 封面（主图 + 标题 + 0–3 张角标小图） |
| | `draft_cover.py` | 生成或更新剪映首页卡片封面 `draft_cover.jpg` |
| **内部工具与效果/音频** | `common.py` | 共享常量、路径、CSV/JSON 读写、剪映版本探测与分屏裁切几何计算 |
| | `loudness.py` | 基于 FFmpeg `ebur128` 实测响度、缓存与人声/BGM 增益计算（由 `build.py` 调用） |
| | `normalize.py` | 两遍 FFmpeg `loudnorm` 将旁白录音归一化为 `-16 LUFS` WAV 副本（由 `build.py` 调用） |
| | `fx.py` | 解析与校验转场、特效、滤镜及片头片尾动画配置（不依赖 `pyJianYingDraft`） |
| | `fx_catalog.py` | 从 `pyJianYingDraft` 枚举导出 `assets/fx_catalog.json`（升级库后重跑） |
| | `fx_draft.py` | 将效果配置写入剪映草稿并做读回核对（由 `build.py` 调用） |
| **旧流程保留** | `story.py` | 旧版 `story_plan.json` 生成与校验入口（新片不再使用） |
| | `match.py` | 旧版拍摄脚本对照表转 `story_plan.json` 入口（新片不再使用） |
| | `plan.py` | 旧版分镜规划入口（其自动挑镜头与节奏算法已被 `narrate.py` 复用） |

## 运行测试

仓库包含 **27 个测试文件**（583 个测试函数 / 664 条 pytest 参数化用例），涵盖编排、同步、响度、卡点、同框、训练模板、封面、HDR 转码与双语工作流图一致性校验。运行全部测试：

```bash
./run_tests.sh
```
