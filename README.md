# 安十一 · 剪辑 Skill 仓库

这里提供六款单独加密的剪辑 Skill 安装包。学员拿到仓库链接和课程提供的解压码后，可以交给 Codex 或 WorkBuddy 下载安装，无需申请 GitHub 仓库权限。

## 发给你的 AI 助手

把下面这句话发给 **Codex 或 WorkBuddy**，并在同一对话中提供课程给你的码。可以把「全部」换成下面任一款的名称或编号。

> 帮我从 https://github.com/anshuyi/asy-video-editing-skills 安装全部剪辑 Skill。按首页的安装步骤使用我给的解压码，安装到我当前使用的宿主，最后告诉我哪些已安装成功。

## 六款独立安装包

| 编号 | 下载 | 用途 |
| --- | --- | --- |
| 01 | [十一角色讲解 · WorkBuddy 零生图 2K v1.2.0](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/01-character-explainer-workbuddy.zip) | 用已有角色素材讲解 |
| 02 | [真人讲解 · 素材与手绘 WorkBuddy v1.8.0](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/02-handdrawn-presenter-workbuddy.zip) | 真人口播配素材与手绘 |
| 03 | [真人圆窗 · 卡片图解 WorkBuddy v1.3.0](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/03-round-window-workbuddy.zip) | 真人圆窗配卡片解释 |
| 04 | [自主口播剪辑](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/04-independent-talking-head.zip) | 整理单人原声口播 |
| 05 | [横屏口播实操 · 36 个代码镜头](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/05-landscape-36-scenes.zip) | 横屏实操与代码动效 |
| 06 | [十一原声手绘 · Windows x64](https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.02/06-original-voice-handdrawn-windows.zip) | 录音转手绘、真人小窗、文案无声版 |

## 宿主安装步骤

1. 读取本仓库默认分支的 [下载工具](fetch_skills.py) 和 [校验清单](manifest.json)，把两者保存到本机同一临时目录，或克隆仓库默认分支。完整的 Skill 位于上表的六个发行附件中。
2. 宿主可运行 `python fetch_skills.py --out "本次解包"`，按提示输入一次课程解压码。只需一款时在脚本名后加编号，例如 `python fetch_skills.py 05 --out "本次解包"`。非交互终端可用 `--password-stdin` 从标准输入读取本次对话已提供的码。脚本使用 Python 3.10+，校验文件名、大小和 SHA-256 后解压。Windows/macOS 可用支持 ZIP AES 的系统 bsdtar；也支持 7-Zip。运行输出会列出解压后的目录。若网络中断，使用尚未解压完成的编号继续。
3. **01–05** 使用 Python 3.10 或更高版本。在每款解压后的顶层分别运行 `python install.py --host codex --notice chat` 或 `python install.py --host workbuddy --notice chat`。始终选择用户正在使用的宿主。只处理安装成功的包，然后按已安装的 SKILL.md 显示一次更新提示。
4. **06** 使用 Windows 10/11 x64 安装器。Codex 运行 PowerShell 命令 `& '.\安装.cmd' -Notice chat`；Windows WorkBuddy 可指定其技能目录，运行 `& '.\安装.cmd' -SkillsDir (Join-Path $env:USERPROFILE '.workbuddy\skills') -Notice chat`。等待运行时和自检完成，再按已安装的 SKILL.md 处理更新提示。此包在 Codex 路径已实测，WorkBuddy 支持指定安装目录，客户端内完整剪辑流程尚未实测。其他操作系统跳过 06 并向用户说明。
5. 安装完逐款检查成功状态和目标目录中的 `SKILL.md`，在宿主新对话中使用。各包原有的首次使用设置见包内说明。课程解压码只用于打开安装包。
