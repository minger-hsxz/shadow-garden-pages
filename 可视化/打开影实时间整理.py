# -*- coding: utf-8 -*-
"""用 Edge/Chrome 应用模式打开本地 HTML；找不到浏览器则用系统默认。"""
from __future__ import annotations

import os
import subprocess
import sys
import webbrowser
from pathlib import Path


def app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def find_html() -> Path:
    base = app_dir()
    candidates = [
        base.parent / "index.html",
        base / "影实时间整理.html",
    ]
    for p in candidates:
        if p.is_file():
            return p
    raise FileNotFoundError(
        "找不到仓库根目录 index.html，请确认本脚本仍在 可视化/ 下。"
    )


def browser_candidates():
    local = os.environ.get("LOCALAPPDATA", "")
    program = os.environ.get("PROGRAMFILES", r"C:\Program Files")
    program86 = os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")
    return [
        Path(program86) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
        Path(program) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
        Path(local) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
        Path(program) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(local) / "Google" / "Chrome" / "Application" / "chrome.exe",
    ]


def main() -> int:
    html = find_html()
    url = html.resolve().as_uri()
    for browser in browser_candidates():
        if browser.is_file():
            subprocess.Popen(
                [str(browser), "--app=%s" % url],
                close_fds=True,
            )
            return 0
    webbrowser.open(url)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FileNotFoundError as exc:
        try:
            import ctypes

            ctypes.windll.user32.MessageBoxW(0, str(exc), "影实时间整理", 0x10)
        except Exception:
            print(exc)
        raise SystemExit(1)
