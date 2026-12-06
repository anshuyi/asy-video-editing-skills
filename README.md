# 安十一 · 剪辑 Skill 仓库

这里提供七款单独加密的剪辑 Skill 安装包。学员拿到仓库链接和课程提供的解压码后，可以交给 Codex 或 WorkBuddy 下载安装，无需申请 GitHub 仓库权限。

## 发给你的 AI 助手

把下面这句话发给 **Codex 或 WorkBuddy**，并在同一对话中提供课程给你的码。可以把「全部」换成下面任一款的名称或编号。

> 帮我从 https://github.com/anshuyi/asy-video-editing-skills 安装全部剪辑 Skill。按首页的安装步骤使用我给的解压码，安装到我当前使用的宿主，最后告诉我哪些已安装成功。

## 七款剪辑 Skill 与样片

点击动图即可观看对应的 MP4 样片。

### 01 · 十一角色讲解 · WorkBuddy 零生图 2K v1.2.0

用已有角色素材讲解。先确认需求，再用任务单列出执行步骤。

[![十一角色讲解 · WorkBuddy 零生图 2K v1.2.0样片](docs/samples/01.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-01)

[播放样片（10.3 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-01) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/01-character-explainer-workbuddy.zip)

### 02 · 真人讲解 · 素材与手绘 WorkBuddy v1.8.0

真人口播配素材与手绘。《怎么找 Skill》开场从真人原景切到手绘步骤，旁边保留本人圆窗。

[![真人讲解 · 素材与手绘 WorkBuddy v1.8.0样片](docs/samples/02.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-02)

[播放样片（10.0 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-02) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/02-handdrawn-presenter-workbuddy.zip)

### 03 · 真人圆窗 · 卡片图解 WorkBuddy v1.3.0

真人圆窗配卡片解释。讲到如何找 Skill 时，卡片逐项展开，真人圆窗保留在画面中。

[![真人圆窗 · 卡片图解 WorkBuddy v1.3.0样片](docs/samples/03.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-03)

[播放样片（10.3 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-03) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/03-round-window-workbuddy.zip)

### 04 · 自主口播剪辑

整理单人原声口播。把书和视频整理成文字版，两张素材卡随口播合并。

[![自主口播剪辑样片](docs/samples/04.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-04)

[播放样片（10.1 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-04) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/04-independent-talking-head.zip)

### 05 · 十一横屏口播实操剪辑 · 现代动效升级版

新版在原有 36 个代码镜头之外，新增 12 个现代动效组件。讲操作可以逐步显示进度，讲对比可以并排展示两种结果。支持亮色和暗色主题，真人画面可在右侧大窗、左侧半屏和左下圆窗间切换。

新版会自动校准口播音量，并限制人声峰值。背景音乐、转场和点击音效的默认音量已调低，可在工程里用 `bgm_db` 单独调节背景音乐。

运行现代动效建议使用 Windows，并准备 Chrome 或 Edge、FFmpeg 和 FFprobe。Python 环境需要 `aiohttp`、`websockets`、`opencv-python`、`numpy` 和 `Pillow`。

[![横屏口播实操经典镜头样片，进度线跟随口播切换步骤](docs/samples/05.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-05)

[播放经典镜头样片（10.0 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-05) · [下载现代动效升级版](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/05-landscape-36-scenes.zip)

### 06 · 十一原声手绘 · Windows x64

录音转手绘、真人小窗、文案无声版。《年度复盘会为什么听不到真话》中，已配好的旁白与手绘动作、字幕同步。

[![十一原声手绘 · Windows x64样片](docs/samples/06.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-06)

[播放样片（9.7 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-06) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/06-original-voice-handdrawn-windows.zip)

### 07 · 辩白风格叙事剪辑

讲到谁，画面就标出谁；讲到金额怎么拆，镜头就在原来的总额上逐笔展开。《付了三千元定金，卖家违约能退六千吗？》用一个虚构的二手相机交易演示这套剪法。换成自己的稿子后，按新旁白的关键词重新安排人物、物件和字幕。

从文稿配音默认使用 MiniMax「温润男声」，需配置自己的 `MINIMAX_API_KEY`。已有录音或带声音的视频可直接剪。渲染需要 Python、Playwright、浏览器、FFmpeg 和 FFprobe；离线转写另需 faster-whisper 和本地模型。

[![二手相机定金案例，金额随温润男声的讲解逐笔拆开](docs/samples/07.gif)](https://anshuyi.github.io/asy-video-editing-skills/#skill-07)

[播放完整样片（40.5 秒）](https://anshuyi.github.io/asy-video-editing-skills/#skill-07) · [下载这款 Skill](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/07-bianbai-story-editor.zip)

## 宿主安装步骤

1. 读取本仓库默认分支的 [下载工具](fetch_skills.py) 和 [校验清单](manifest.json)，把两者保存到本机同一临时目录，或克隆仓库默认分支。完整的 Skill 位于各款对应的发行附件中。
2. 宿主可运行 `python fetch_skills.py --out "本次解包"`，按提示输入一次课程解压码。只需一款时在脚本名后加编号，例如 `python fetch_skills.py 05 --out "本次解包"`。非交互终端可用 `--password-stdin` 从标准输入读取本次对话已提供的码。脚本使用 Python 3.10+，校验文件名、大小和 SHA-256 后解压。Windows/macOS 可用支持 ZIP AES 的系统 bsdtar；也支持 7-Zip。运行输出会列出解压后的目录。若网络中断，使用尚未解压完成的编号继续。
3. **01–05、07** 使用 Python 3.10 或更高版本。在每款解压后的顶层分别运行 `python install.py --host codex --notice chat` 或 `python install.py --host workbuddy --notice chat`。始终选择用户正在使用的宿主。只处理安装成功的包，然后按已安装的 SKILL.md 显示一次更新提示。
4. **06** 使用 Windows 10/11 x64 安装器。Codex 运行 PowerShell 命令 `& '.\安装.cmd' -Notice chat`；Windows WorkBuddy 可指定其技能目录，运行 `& '.\安装.cmd' -SkillsDir (Join-Path $env:USERPROFILE '.workbuddy\skills') -Notice chat`。等待运行时和自检完成，再按已安装的 SKILL.md 处理更新提示。此包在 Codex 路径已实测，WorkBuddy 支持指定安装目录，客户端内完整剪辑流程尚未实测。其他操作系统跳过 06 并向用户说明。
5. 安装完逐款检查成功状态和目标目录中的 `SKILL.md`，在宿主新对话中使用。各包原有的首次使用设置见包内说明。课程解压码只用于打开安装包。
