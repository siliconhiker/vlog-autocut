<h1 align="center">vlog-autocut</h1>

<p align="center"><b>简体中文</b> | <a href="README.en.md">English</a></p>

<p align="center">
  <b>把旅行、户外或运动训练（跑步 / 骑行 / 健身）素材文件夹，变成剪映专业版 11.6+（macOS，已实测至 11.9）能直接打开、按故事排好的多轨粗剪草稿。</b><br>
  AI 在本机看懂画面与语音、写故事或对齐拍摄脚本，配好字幕、旁白、卡点 BGM、画中画与开场——你只需要在剪映里精修和导出。
</p>

<p align="center">
  <img alt="macOS" src="https://img.shields.io/badge/macOS-only-111111?style=flat-square&logo=apple&logoColor=white">
  <img alt="剪映专业版 11.6+" src="https://img.shields.io/badge/%E5%89%AA%E6%98%A0%E4%B8%93%E4%B8%9A%E7%89%88-11.6%2B-081431?style=flat-square">
  <a href="https://www.python.org/"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Antigravity-bf4520?style=flat-square">
  <a href="https://github.com/siliconhiker/vlog-autocut/actions/workflows/test.yml"><img alt="test" src="https://img.shields.io/github/actions/workflow/status/siliconhiker/vlog-autocut/test.yml?branch=main&style=flat-square&label=test"></a>
  <a href="./LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-1F6FEB?style=flat-square"></a>
  <a href="https://linux.do"><img alt="LINUX DO" src="https://img.shields.io/badge/LINUX-DO-FFB003.svg?style=flat-square&logo=data:image/svg%2bxml;base64,DQo8c3ZnIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgd2lkdGg9IjEwMCIgaGVpZ2h0PSIxMDAiPjxwYXRoIGQ9Ik00Ni44Mi0uMDU1aDYuMjVxMjMuOTY5IDIuMDYyIDM4IDIxLjQyNmM1LjI1OCA3LjY3NiA4LjIxNSAxNi4xNTYgOC44NzUgMjUuNDV2Ni4yNXEtMi4wNjQgMjMuOTY4LTIxLjQzIDM4LTExLjUxMiA3Ljg4NS0yNS40NDUgOC44NzRoLTYuMjVxLTIzLjk3LTIuMDY0LTM4LjAwNC0yMS40M1EuOTcxIDY3LjA1Ni0uMDU0IDUzLjE4di02LjQ3M0MxLjM2MiAzMC43ODEgOC41MDMgMTguMTQ4IDIxLjM3IDguODE3IDI5LjA0NyAzLjU2MiAzNy41MjcuNjA0IDQ2LjgyMS0uMDU2IiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZWNlY2VjO2ZpbGwtb3BhY2l0eToxIi8+PHBhdGggZD0iTTQ3LjI2NiAyLjk1N3EyMi41My0uNjUgMzcuNzc3IDE1LjczOGE0OS43IDQ5LjcgMCAwIDEgNi44NjcgMTAuMTU3cS00MS45NjQuMjIyLTgzLjkzIDAgOS43NS0xOC42MTYgMzAuMDI0LTI0LjM4N2E2MSA2MSAwIDAgMSA5LjI2Mi0xLjUwOCIgc3R5bGU9InN0cm9rZTpub25lO2ZpbGwtcnVsZTpldmVub2RkO2ZpbGw6IzE5MTkxOTtmaWxsLW9wYWNpdHk6MSIvPjxwYXRoIGQ9Ik03Ljk4IDcwLjkyNmMyNy45NzctLjAzNSA1NS45NTQgMCA4My45My4xMTNRODMuNDI2IDg3LjQ3MyA2Ni4xMyA5NC4wODZxLTE4LjgxIDYuNTQ0LTM2LjgzMi0xLjg5OC0xNC4yMDMtNy4wOS0yMS4zMTctMjEuMjYyIiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZjlhZjAwO2ZpbGwtb3BhY2l0eToxIi8+PC9zdmc+"></a>
</p>

<p align="center"><a href="https://github.com/siliconhiker/vlog-autocut/raw/main/docs/promo-v2/promo.mp4"><img alt="宣传片 2.0：一次完整的出片（点击播放）" src="docs/promo-v2/poster.jpg" width="100%"></a></p>

<p align="center"><sub>2 分 44 秒宣传片：一期杭州标毅线越野跑 vlog 从拍摄前到发布的完整流程（人脸已打码，作者自录旁白，本机 <a href="docs/promo-v2/">Remotion</a> 渲染）。<br>
⬇ <a href="https://github.com/siliconhiker/vlog-autocut/raw/main/docs/promo-v2/promo.mp4">下载 mp4</a></sub></p>

---

## 核心亮点

- **故事优先的双轨工作流**：旅行 / 户外 vlog 按导演结构（`钩子 / 铺垫 / 转折 / 高潮 / 收尾`）编排——既可拍完交给 AI 写故事，也可出发前先写 `拍摄脚本.md`、拍完按脚本剪；另内置**运动训练模板**（跑步 / 骑行 / 力量），自动生成场地 + 训练计划 + GPX 轨迹动画片头、顶部配速/组数说明文字（`caption`）与专属训练封面，不录旁白也能成片。
- **100% 本地隐私，零额外 API 费用**：原始音视频绝不离开本机——本地 `faster-whisper` 离线转写语音，由你自己的编程 Agent（Claude Code、Codex、Antigravity 等）看本地联系表理解画面，无需第三方 VLM API 或云端上传。
- **纯本地 Markdown 人工把关**：拍摄脚本和剪辑编排均以本地 JSON 为唯一准，同步生成手机也能编辑的 Markdown（`拍摄脚本.md`、`旁白稿.md`、带缩略图的 `剪辑确认.md`），用 Obsidian / iCloud 或任意编辑器勾改后由 `sync.py` 带三方冲突检测写回。
- **素材零复制的剪映多轨原生草稿**：最多自动构建 9 条轨道——主视频、分屏 / 小窗同框画中画、GPX 路线轨迹小窗与海拔进度条、响度归一化旁白（`-16 LUFS`、重录识别、J-cut）、卡点与人声自动压低的 BGM、底部字幕、顶部说明文字、转场 / 特效 / 滤镜、自带原创免版权音乐的快切开场，并自动拦截未转码的 iPhone HDR 素材。
- **从拍摄前到发布一站式衔接**：打通拍摄脚本 → 剪映粗剪草稿 → 剪映首页封面 → 小红书 4:3 / 3:4 封面（`cover.py` / `training.py --cover`）与 10 个话题标签。

## 工作流概览

<p align="center">
  <img alt="vlog-autocut 工作流：素材 → 盘点打分 → Agent 看联系表写画面描述、本地 Whisper 转写语音 → Agent 写故事 → 编排与卡点 → 确认 → 生成带字幕的剪映草稿" src="docs/workflow.png" width="100%">
</p>

1. **拍摄前（可选）**：让 Agent 先写 `拍摄脚本.md`（主题、镜头清单、口播要点与旁白提示），出门手机随时勾选和记备注。
2. **看懂素材 & 写故事**：本地盘点（`probe.py`）、抽帧判糊（`frames.py`）、离线 Whisper 转写（`transcribe.py`），Agent 看联系表写出场景描述，按导演结构或训练模板排出 `narration_plan.json`（可选快切开场或训练片头）。
3. **Markdown 确认 & 卡点试排**：自动避坏帧、分析 BGM 拍点并试排时长，生成带缩略图的 `剪辑确认.md`；你勾改几轮，`sync.py` 双向同步直到满意。
4. **剪映草稿 & 封面发布**：落地原生多轨剪映草稿（含自检、响度均衡、可选 GPX 叠层与 HDR→SDR 检查），顺手生成小红书封面与话题标签，打开剪映精修导出。

> 完整步骤表、三份 Markdown 样例截图、全部 9 条轨道与输入输出详见 **[工作流与输入输出](docs/workflow.md)**。

## 快速开始

**前置条件**：macOS · 剪映专业版 11.6+（已实测至 11.9）· Python ≥ 3.10 & [uv](https://docs.astral.sh/uv/) · `ffmpeg`（`brew install ffmpeg`）· 任一支持视觉的 Agent Skills 编程助手（Claude Code / Codex / Antigravity 等）。

**安装（三选一）**：

```bash
# 1. skills CLI（推荐；日后用 `npx skills update -g` 更新）
npx skills add siliconhiker/vlog-autocut -g -a claude-code    # Claude Code: ~/.claude/skills/
npx skills add siliconhiker/vlog-autocut -g -a codex          # Codex: ~/.codex/skills/
npx skills add siliconhiker/vlog-autocut -g -a antigravity    # Antigravity: ~/.gemini/antigravity/skills/
```

```text
# 2. Claude Code 插件市场（技能名带前缀 vlog-autocut:vlog-autocut）
/plugin marketplace add siliconhiker/vlog-autocut
/plugin install vlog-autocut@vlog-autocut
```

```bash
# 3. git clone + 软链（适合开发；目标目录按所用 Agent 替换）
git clone https://github.com/siliconhiker/vlog-autocut.git && cd vlog-autocut
mkdir -p ~/.claude/skills && ln -sfn "$PWD/skills/vlog-autocut" ~/.claude/skills/vlog-autocut
```

> **旧名迁移**：本项目原名 `jianying-autocut`，装过旧版请先删除 `~/.claude/skills/jianying-autocut`（或卸载旧同名插件）再重装。

**在你的 Agent 里直接说**：

```text
把 ~/Videos/my-trip 这个文件夹剪成旅行 vlog，只用原声，要快切开场，背景是两天徒步，配 ~/Music/xxx.mp3。
下周去枸杞岛玩两天，帮我写一份拍摄脚本。
我拍完回来了，素材在 ~/Videos/gouqi，按拍摄脚本剪。
旁白录好了在 ~/Voice/gouqi/，素材在 ~/Videos/gouqi，按旁白剪一版，配 ~/Music/xxx.mp3。
把 ~/Videos/run-10k 剪成跑步训练 vlog，10KM 慢跑（9km 6'30 + 1km 4'30），地点世纪公园，目录里有 GPX，不录旁白。
```

## 文档导航

| 文档 | 内容 |
|---|---|
| **[工作流与输入输出](docs/workflow.md)** | 拍摄前到发布完整步骤表、三份本地 Markdown 样例、全部 9 条剪映轨道、演进方向 |
| **[功能与场景指南](docs/features.md)** | 可组合选项矩阵、功能清单、旅行 / 训练模板、快切开场、GPX 轨迹、同框分屏、混音卡点与封面 |
| **[环境依赖、手动 CLI 与目录结构](docs/cli-and-setup.md)** | 全部 PEP 723 依赖、安装细节、按顺序运行的手动命令、全部 24 个脚本与测试说明 |
| **[当前限制与不做清单](docs/limitations.md)** | 剪映加密与平台限制、抽帧 / Whisper / 卡点边界、设计取舍与不做项 |
| **[待办与路线图](docs/TODO.md)** | 规划中的能力与已知取舍 |

## 鸣谢与许可证

- **[GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft)** & **[aoguai/pyJianYingDraft](https://github.com/aoguai/pyJianYingDraft)**（Apache-2.0，锁定提交 `69cee12`）：Python 剪映草稿生成基础。
- **[zenstory-ai/video-recap-skills](https://github.com/zenstory-ai/video-recap-skills)**（MIT, © 2026 PiteChen）：收录 `video-script` 导演方法文档（见 [`vendor/LICENSE-video-recap-skills`](skills/vlog-autocut/vendor/LICENSE-video-recap-skills)）。
- **[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)**（MIT）：工作流图设计系统。
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)**（MIT）与 **[FFmpeg](https://ffmpeg.org/)**（系统安装）：本地语音转写、静音检测与 EBU R128 响度测量。
- 网络教程《剪映自动化粗剪 · 即抄提示词（适配剪映 11.6）》：版本对齐、素材零复制等踩坑经验来源。

本项目以 [MIT](LICENSE) 许可证发布；`vendor/` 下的收录代码保留其原始 MIT 许可证。
