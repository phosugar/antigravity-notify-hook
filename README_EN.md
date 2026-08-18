# 🔔 Antigravity Notify Hook

<p align="center">
  <b>English</b> | <a href="./README.md">简体中文</a>
</p>

> A lightweight, ultra-fast Windows desktop floating capsule notification extension for **Google Antigravity** with instant click-to-focus window switching.

---

## ✨ Features

- 🎯 **Accurate Trigger Scenarios**:
  - **Task Completed (`Stop`)**: Fires once when all tool calls and generation finish.
  - **Requires User Decision (`ask_question`)**: Fires when the assistant presents an interactive selection or prompt.
  - **Zero intermediate noise**: Stays completely silent during background tool execution.
- ⚡ **Instant Click-to-Focus (<5ms)**:
  - Click the floating card anywhere to immediately restore and bring the Antigravity IDE window to the foreground (powered by pure in-memory Win32 `AttachThreadInput` & `SetForegroundWindow`).
  - Instantly dismisses the popup (0ms).
- 🎨 **Modern Minimalist Capsule UI**:
  - Dark obsidian theme (`#181825`) with soft glowing status icons (`✦` for completion, `❓` for decisions).
  - Compact non-intrusive dimensions (`270×68px`) with native Windows 11 DWM rounded corners.
  - 4.0-second auto-close timeout.
- 🎵 **Ultra-Gentle Audio Feedback**:
  - Uses Windows native high-sample PCM audio (`Windows Navigation Start`) for a subtle, pleasant micro-click without harsh buzzer/distortion.
- 🌐 **Global Multi-Workspace Support**:
  - Discovered automatically by Antigravity across all workspaces and conversations.

---

## 📦 Quick Installation

### Option 1: One-Click PowerShell Script (Recommended)

1. Clone or download this repository:
   ```bash
   git clone git@github.com:phosugar/antigravity-notify-hook.git
   cd antigravity-notify-hook
   ```

2. Run the installer in PowerShell:
   ```powershell
   .\install.ps1
   ```

### Option 2: Manual Installation

Copy the entire repository folder into your global Antigravity plugins directory:
```text
C:\Users\<YourUsername>\.gemini\config\plugins\antigravity-notify-hook\
├── plugin.json
├── hooks.json
└── scripts\
    ├── notify_hook.py
    └── toast_worker.py
```

---

## 🛠️ Requirements

- **OS**: Windows 10 / Windows 11 (64-bit)
- **Python**: Python 3.8+ installed on system PATH
- **Antigravity IDE**: Google Antigravity IDE / Antigravity 2.0

---

## ⚙️ Configuration & Customization

You can customize behavior by modifying `scripts/toast_worker.py`:

| Parameter | Default | Description |
| :--- | :--- | :--- |
| `ENABLE_SOUND` | `True` | Set to `False` to completely mute notification audio |
| `w, h` | `270, 68` | Width and height of the floating capsule card |
| `root.after(4000, ...)` | `4000` | Auto-dismiss duration in milliseconds (4.0s) |

---

## 🗑️ Uninstallation

Run in PowerShell:
```powershell
.\uninstall.ps1
```
Or delete the folder `~/.gemini/config/plugins/antigravity-notify-hook`.

---

## 📄 License

[MIT License](LICENSE) © 2026 phosugar
