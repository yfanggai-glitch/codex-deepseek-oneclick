#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Codex 接 DeepSeek 一键配置（Windows / Mac 通用）
只在本机运行：Key 只写进本机 ~/.codex/config.toml，不上传任何服务器。
"""
import os, sys, platform, webbrowser, shutil, datetime, re, json
try:
    import urllib.request, urllib.error
except Exception:
    urllib = None

CODEX_DIR = os.path.join(os.path.expanduser("~"), ".codex")
CONFIG = os.path.join(CODEX_DIR, "config.toml")

URLS = {
    "codex": "https://openai.com/codex/",
    "deepseek": "https://platform.deepseek.com/api_keys",
    "ccswitch": "https://github.com/farion1231/cc-switch/releases",
}

def pause(msg="弄好后按回车继续..."):
    try: input(msg)
    except EOFError: pass

def ask_yes(msg):
    try: return input(msg + " (y/n): ").strip().lower() in ("y","yes","是","")
    except EOFError: return False

def strip_old(text):
    # 去掉旧的顶层 model 相关行和 deepseek provider 段，保留其他配置
    lines, out, skip = text.splitlines(), [], False
    for ln in lines:
        s = ln.strip()
        if s.startswith("["):
            skip = s.replace(" ","") in ("[model_providers.deepseek]","[model_providers.custom]")
        if skip: continue
        if re.match(r'^(model|model_provider|forced_login_method|model_reasoning_effort)\s*=', s):
            continue
        out.append(ln)
    return "\n".join(out).strip()

def write_config(key, model):
    os.makedirs(CODEX_DIR, exist_ok=True)
    old = ""
    if os.path.exists(CONFIG):
        bak = CONFIG + ".bak-" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        shutil.copy2(CONFIG, bak)
        print(f"已备份旧配置 -> {bak}")
        with open(CONFIG, encoding="utf-8", errors="ignore") as f: old = f.read()
    head = f'''model = "{model}"
model_provider = "deepseek"
forced_login_method = "api"
model_reasoning_effort = "high"

[model_providers.deepseek]
name = "deepseek"
base_url = "https://api.deepseek.com/"
wire_api = "responses"
experimental_bearer_token = "{key}"
'''
    rest = strip_old(old)
    with open(CONFIG, "w", encoding="utf-8") as f:
        f.write(head + ("\n" + rest + "\n" if rest else ""))
    try: os.chmod(CONFIG, 0o600)
    except Exception: pass
    print(f"配置已写入 {CONFIG}")

def test_key(key):
    if urllib is None: return None, "无法联网测试"
    req = urllib.request.Request("https://api.deepseek.com/models",
        headers={"Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read().decode())
            ids = [m.get("id") for m in data.get("data", [])]
            return True, "可用模型: " + ", ".join([i for i in ids if i][:8])
    except urllib.error.HTTPError as e:
        if e.code == 401: return False, "401：Key 无效或复制不完整（检查空格/漏字符）"
        if e.code == 402: return False, "402：余额不足，去开放平台充值（注意别充到聊天App）"
        return False, f"HTTP {e.code}"
    except Exception as e:
        return None, f"网络测试失败（{e}），配置已写好，可打开 Codex 再试"

def main():
    print("="*52)
    print("  Codex 接 DeepSeek 一键配置")
    print(f"  系统: {platform.system()} {platform.machine()}")
    print("  Key 只存本机，不上传。")
    print("="*52)
    print("\n【第1步】确认装了 Codex（桌面版或命令行版都行）")
    if not ask_yes("已经装好 Codex 了吗？没装我帮你打开官网"):
        webbrowser.open(URLS["codex"])
        print("已打开 Codex 官网。Mac 注意选对芯片版（M芯片=Apple Silicon）。")
        pause("装好并打开过一次后，按回车继续...")
    print("\n【第2步】拿 DeepSeek API Key")
    print("需要：开放平台注册 -> 充值(先充10元) -> API Keys -> 创建 -> 一键复制")
    print("注意：开放平台和 DeepSeek 聊天App 不是一回事，钱不通用，别充错。")
    if ask_yes("需要我打开 DeepSeek 开放平台吗？"):
        webbrowser.open(URLS["deepseek"])
        pause("拿到 Key 后，按回车继续...")
    key = ""
    while not key:
        try: key = input("\n【第3步】把 API Key 粘贴到这里（只存本机）: ").strip()
        except EOFError: break
        if key and not key.startswith("sk-"):
            print("提醒：DeepSeek Key 一般以 sk- 开头，请确认没粘错（网址不能填这里）。")
            if not ask_yes("确定就用这个吗？"): key = ""
    if not key:
        print("没有 Key，先去开放平台创建后再运行本程序。"); return
    print("\n选模型：1=deepseek-flash(快/省钱,推荐)  2=deepseek-v4-pro(强/贵一点)")
    choice = ""
    try: choice = input("输入 1 或 2，直接回车=1: ").strip()
    except EOFError: pass
    model = "deepseek-v4-pro" if choice == "2" else "deepseek-flash"
    print("\n【第4步】写入配置...")
    write_config(key, model)
    print("\n【第5步】测试 Key 连通性...")
    ok, msg = test_key(key)
    print(("✅ " if ok else "⚠️ ") + msg)
    print("\n【最后】完全退出 Codex 再重开（Windows右键任务栏退出 / Mac按 Command+Q）")
    print("新建任务选一个空文件夹，发送：帮我写一个待办清单小工具，先说你打算怎么做")
    print("能回话就是通了。模型别在 Codex 菜单里乱选，菜单里是官方模型。")
    print("\n想用 CC Switch 管理多模型切换（可选）：", URLS["ccswitch"])
    print("桌面版若看不到模型：先用免费 ChatGPT 账号登录一次，再在 CC Switch 开")
    print("「设置->应用配置->Codex->切换第三方时保留官方登录」。DeepSeek 预设直连，不用开本地路由。")
    pause("\n按回车结束...")

if __name__ == "__main__":
    main()
