# -*- coding: utf-8 -*-
"""
Antigravity Notification Hook
=============================
Strictly fires ONLY on:
1. Stop: Entire agent execution loop ends and conversation output is 100% complete.
2. ask_question: Agent pauses to wait for user to make a choice/respond.
"""

import sys
import subprocess
import os
import argparse

def pop_toast(title, message, is_warning=False):
    """Spawns the GUI popup detached in background."""
    worker_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "toast_worker.py")
    warn_flag = "1" if is_warning else "0"
    try:
        flags = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
        subprocess.Popen(
            [sys.executable, worker_script, title, message, warn_flag],
            creationflags=flags,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            close_fds=True
        )
    except Exception:
        pass

def main():
    parser = argparse.ArgumentParser(description="Antigravity Notification Hook")
    parser.add_argument("--event", choices=["stop", "ask_question", "test"], default="stop")
    args = parser.parse_args()

    if args.event == "ask_question":
        title = "需要您做出选择"
        msg = "点击快速回到 Antigravity"
        pop_toast(title, msg, is_warning=True)
        sys.stdout.write('{"decision":"allow"}\n')
    elif args.event == "test":
        title = "弹窗测试"
        msg = "点击卡片秒回 Antigravity"
        pop_toast(title, msg, is_warning=False)
        sys.stdout.write('{}\n')
    elif args.event == "stop":
        title = "任务已完成"
        msg = "点击快速回到 Antigravity"
        pop_toast(title, msg, is_warning=False)
        sys.stdout.write('{}\n')

    sys.stdout.flush()

if __name__ == "__main__":
    main()
