# -*- coding: utf-8 -*-
"""
Antigravity Ultra-Fast Compact Toast Worker
==========================================
- Compact capsule design (270x68)
- Windows DWM rounded corners
- Instant (<5ms) Win32 AttachThreadInput focus switch to Antigravity IDE
- Immediate window dismiss on click (0ms)
- 4.0s comfortable auto-close timeout
- Soft subtle click audio
"""

import sys
import tkinter as tk
import ctypes
from ctypes import wintypes
import winsound
import os

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32
dwmapi = ctypes.windll.dwmapi

ENABLE_SOUND = True

def play_soft_sound():
    if not ENABLE_SOUND:
        return
    try:
        wav = r"C:\Windows\Media\Windows Navigation Start.wav"
        if os.path.exists(wav):
            winsound.PlaySound(wav, winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception:
        pass

def fast_activate_antigravity():
    """Zero-latency pure Win32 window focus switch (<5ms)."""
    target_hwnd = None

    @ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
    def enum_cb(hwnd, lparam):
        nonlocal target_hwnd
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            if length > 0:
                buf = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buf, length + 1)
                title = buf.value
                t_lower = title.lower()
                if "antigravity" in t_lower or "反重力" in t_lower:
                    if title != "Antigravity_Notification_Popup":
                        target_hwnd = hwnd
                        return False
        return True

    user32.EnumWindows(enum_cb, 0)

    if target_hwnd:
        cur_thread_id = kernel32.GetCurrentThreadId()
        target_thread_id = user32.GetWindowThreadProcessId(target_hwnd, None)
        
        user32.AttachThreadInput(cur_thread_id, target_thread_id, True)
        if user32.IsIconic(target_hwnd):
            user32.ShowWindow(target_hwnd, 9)  # SW_RESTORE
        else:
            user32.ShowWindow(target_hwnd, 5)  # SW_SHOW
        user32.SetForegroundWindow(target_hwnd)
        user32.BringWindowToTop(target_hwnd)
        user32.SetFocus(target_hwnd)
        user32.AttachThreadInput(cur_thread_id, target_thread_id, False)

def run(title="任务已完成", message="点击快速回到 Antigravity", is_warning=False):
    play_soft_sound()

    root = tk.Tk()
    root.title("Antigravity_Notification_Popup")
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.attributes("-alpha", 0.96)

    # Theme colors
    bg_color = "#181825"
    border_color = "#f38ba8" if is_warning else "#89b4fa"
    title_color = "#cdd6f4"
    sub_color = "#a6adc8"
    icon_color = "#f9e2af" if is_warning else "#89b4fa"
    icon_symbol = "❓" if is_warning else "✦"

    root.configure(bg=bg_color)

    # Ultra-compact non-intrusive size
    w, h = 270, 68
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    x = screen_w - w - 20
    y = screen_h - h - 50
    root.geometry(f"{w}x{h}+{x}+{y}")

    # Windows 11 DWM rounded corners
    try:
        hwnd = user32.GetParent(root.winfo_id()) or root.winfo_id()
        DWMWA_WINDOW_CORNER_PREFERENCE = 33
        DWMWCP_ROUND = ctypes.c_int(2)
        dwmapi.DwmSetWindowAttribute(hwnd, DWMWA_WINDOW_CORNER_PREFERENCE, ctypes.byref(DWMWCP_ROUND), ctypes.sizeof(DWMWCP_ROUND))
    except Exception:
        pass

    # Main Card Container
    card = tk.Frame(root, bg=bg_color, highlightbackground=border_color, highlightthickness=1, cursor="hand2")
    card.pack(fill="both", expand=True)

    # Left accent badge
    left_badge = tk.Frame(card, bg="#1e1e2e", width=44)
    left_badge.pack(side="left", fill="y")
    left_badge.pack_propagate(False)

    lbl_badge_icon = tk.Label(left_badge, text=icon_symbol, font=("Segoe UI Emoji", 13), bg="#1e1e2e", fg=icon_color, cursor="hand2")
    lbl_badge_icon.pack(expand=True)

    # Right Content Area
    content = tk.Frame(card, bg=bg_color, cursor="hand2")
    content.pack(side="left", fill="both", expand=True, padx=(10, 8), pady=10)

    header = tk.Frame(content, bg=bg_color, cursor="hand2")
    header.pack(fill="x")

    lbl_title = tk.Label(header, text=title, font=("Microsoft YaHei UI", 9, "bold"), bg=bg_color, fg=title_color, cursor="hand2")
    lbl_title.pack(side="left")

    def on_close(event=None):
        try:
            root.destroy()
        except Exception:
            pass

    btn_close = tk.Label(header, text="✕", font=("Microsoft YaHei UI", 8), bg=bg_color, fg="#585b70", cursor="arrow")
    btn_close.pack(side="right")
    btn_close.bind("<Button-1>", on_close)

    lbl_sub = tk.Label(content, text=message, font=("Microsoft YaHei UI", 8), bg=bg_color, fg=sub_color, cursor="hand2", anchor="w")
    lbl_sub.pack(fill="x", pady=(2, 0))

    def on_click(event=None):
        root.withdraw()
        root.update()
        fast_activate_antigravity()
        root.destroy()

    for w_elem in [card, left_badge, lbl_badge_icon, content, header, lbl_title, lbl_sub]:
        w_elem.bind("<Button-1>", on_click)

    # Auto close after 4.0 seconds
    root.after(4000, on_close)
    root.mainloop()

if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else "任务已完成"
    m = sys.argv[2] if len(sys.argv) > 2 else "点击快速回到 Antigravity"
    w = (sys.argv[3] == "1") if len(sys.argv) > 3 else False
    run(t, m, w)
