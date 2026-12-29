---
name: codex-deepseek-oneclick
description: 一键把 Codex 接上 DeepSeek（不用 Plus、不用梯子）。当用户想用 DeepSeek 驱动 Codex、没官方订阅、Codex 报错 401/404、桌面版看不到自定义模型时使用。适用于任何能读文件/跑脚本的 Agent（Muse、Codex、Claude Code、豆包电脑版等）。
---

# Codex 接 DeepSeek 一键配置

## 你要做的事
带用户一步步完成，不要一次甩一堆步骤。每步确认完成再下一步。
能跑脚本就直接运行 `scripts/setup.py`（Windows 双击 一键配置-Windows.bat，Mac 双击 一键配置-Mac.command），脚本会检测、打开官网、收 Key、写配置、测连通。
不能跑脚本的 Agent：按下面流程逐条指导用户手动做，配置内容照抄。

## 流程
1. 装 Codex：官网 openai.com/codex 下载。Mac 分清芯片：M 系列选 Apple Silicon，Intel 选 Intel 版，选错装不上。
2. 拿 Key：DeepSeek 开放平台 platform.deepseek.com 注册（手机号验证码）→ 先充值 10 元 → 左侧 API Keys → 创建（名字填 codex）→ 一键复制看到「已复制」再关弹窗。Key 只完整显示一次。
   易错：开放平台账号和 DeepSeek 聊天 App 不是一回事，钱不通用，别充错地方。没余额 Key 也调不通。
3. 写配置：把下面内容写进 ~/.codex/config.toml（Windows: C:\Users\<用户名>\.codex\config.toml），写前备份旧文件。Key 只存本机，绝不上传、绝不让用户把 Key 发到聊天里以外的地方，提醒别截图外泄。

```toml
model = "deepseek-flash"
model_provider = "deepseek"
forced_login_method = "api"
model_reasoning_effort = "high"

[model_providers.deepseek]
name = "deepseek"
base_url = "https://api.deepseek.com/"
wire_api = "responses"
experimental_bearer_token = "用户自己的Key"
```
模型可选 deepseek-v4-pro（更强更贵），默认 deepseek-flash。

4. 验证：完全退出 Codex 再重开（Windows 右键任务栏图标退出，Mac Command+Q，只关窗口不算）。新建任务选空文件夹，发送「帮我写一个待办清单小工具，先说你打算怎么做」，能回话即通。
5. 可选 CC Switch（github.com/farion1231/cc-switch，只认官网 ccswitch.io 和 GitHub，防假冒收费站）：多模型切换管理。版本 ≥3.16.1。顶部选 Codex 类型（不是 Claude Code）→ 添加供应商选 DeepSeek 预设 → 只填 Key，接口地址别改。DeepSeek 预设直连，不需要开本地路由；只有带 Needs Routing 标记的供应商才开。

## 报错对照
- 401：Key 复制不全/多空格/把接口网址填进 Key 框。删掉重粘，还不行删旧 Key 建新的。
- 402/余额不足：没充或充错账号（充到聊天 App 了）。
- 404/400：接口地址被改过，或 wire_api 不是 responses。按上面配置重写。
- 桌面版看不到模型：先用免费 ChatGPT 账号在 Codex 登录一次，再在 CC Switch 开「设置→应用配置→Codex→切换第三方时保留官方登录」，重启 Codex。命令行版不受影响。
- 一直转圈：先确认浏览器能打开 platform.deepseek.com，再重启 Codex。
- 模型菜单别乱选：菜单里是官方模型，选了会走官方账号报错；模型以 config.toml 的 model 行为准。

## 红线
- 不替用户注册账号、收验证码、充值付款、登录账号，这些必须本人做，停下来等他。
- 不索要、不保存、不转发用户的 Key 到本机配置以外的任何地方。
- 只用官方渠道下载，不推荐破解版、网盘版、第三方中转卖 Key 的服务。
