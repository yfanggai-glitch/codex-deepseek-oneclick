# Codex 接 DeepSeek 一键配置包

没 Plus、没梯子，大学生零基础把 Codex 接上 DeepSeek。
Windows + Mac 双平台，双击就能跑；也附通用 Skill，任何 Agent 都能带你弄。

## 快速开始

1. 下载本仓库（Code → Download ZIP），解压
2. 双击运行：
   - Windows：`一键配置-Windows.bat`
   - Mac：`一键配置-Mac.command`（打不开就右键 → 打开）
3. 跟着窗口提示：装 Codex → 去 DeepSeek 开放平台拿 Key → 粘贴 Key
4. 自动写配置、测连通，看到 ✅ 后完全退出 Codex 再重开验证

详细步骤看 [`先看我-怎么做.txt`](先看我-怎么做.txt)。

## 有 Agent 的人

- 能读 Skill 的 Agent（Muse / Codex / Claude Code 等）：把 [`SKILL.md`](SKILL.md) 给它
- 豆包 / Kimi 等任意 Agent：复制 [`给任何Agent的说明.txt`](给任何Agent的说明.txt) 整段发给它

## 费用

Codex 免费，只花 DeepSeek 按量费用，先充 10 元够试很久。

## 安全

- Key 只存在你自己电脑的 `~/.codex/config.toml`，不上传任何服务器
- 只从官网下载：openai.com/codex、platform.deepseek.com
- CC Switch 只认 ccswitch.io 和 github.com/farion1231/cc-switch，防假冒收费站
- 别用破解版，别买第三方中转 Key，别把 Key 发给任何人

## 报错速查

| 现象 | 原因 |
|---|---|
| 看不到 DeepSeek 模型 | 没用免费 ChatGPT 账号登录一次，或 CC Switch 没开「保留官方登录」 |
| 401 | Key 复制不全 / 多空格 / 把网址填进 Key 框 |
| 余额不足 | 没充，或充到 DeepSeek 聊天 App 了（开放平台单独充） |
| 404/400 | 接口地址被改过，重新跑一键包 |
| 一直转圈 | 先确认浏览器能打开 platform.deepseek.com |

## 说明

本项目是个人整理的配置工具，与 OpenAI、DeepSeek、CC Switch 官方无关。
