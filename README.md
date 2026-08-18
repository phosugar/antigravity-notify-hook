# 🔔 Antigravity 桌面极速通知钩子插件

<p align="center">
  <a href="./README_EN.md">English</a> | <b>简体中文</b>
</p>

> 专为 **Google Antigravity** 打造的 Windows 桌面微型悬浮胶囊通知扩展。具备**精准触发**、**毫秒级点击秒切窗口**与**轻柔微触音效**特性。

---

## ✨ 核心特性

- 🎯 **精准触发，杜绝打扰**：
  - **任务全部完成（`Stop`）**：仅在所有工具调用与内容输出彻底结束时触发一次。
  - **等待用户决策（`ask_question`）**：当助手弹出选择框或交互提问时触发。
  - **后台静默**：多步任务执行中（代码编辑、执行命令等中间过程）保持绝对静默。
- ⚡ **毫秒级点击秒回（<5ms）**：
  - 在浏览其他软件（如 QQ、浏览器）时，点击卡片任意区域，通过纯内存级 Win32 API 瞬间将 Antigravity IDE 窗口还原并置顶前台。
  - 点击同时以 0ms 延迟关闭弹窗，无需等待倒计时。
- 🎨 **极简深色微型胶囊 UI**：
  - 采用 Windows 11 DWM 硬件级窗口圆角；
  - `270×68px` 极简尺寸，紧贴右下角任务栏上方，不遮挡工作区域；
  - 配备状态图标徽章（`✦` 任务完成 / `❓` 等待选择）与右上角快速关闭按钮。
- 🎵 **轻柔微触感提示音**：
  - 调用 Windows 原生 PCM 高采样音频（`Windows Navigation Start`），0.05 秒微触低分贝反馈，彻底告别破音与刺耳蜂鸣。
- 🌐 **全局多工作区通用**：
  - 封装为 Antigravity 标准全局插件，安装一次即可在**任何工作区、任何新会话**中自动生效。

---

## 📦 快速安装

### 方式一：PowerShell 一键安装（推荐）

1. 克隆或下载本仓库：
   ```bash
   git clone git@github.com:phosugar/antigravity-notify-hook.git
   cd antigravity-notify-hook
   ```

2. 在 PowerShell 中运行安装脚本：
   ```powershell
   .\install.ps1
   ```

---

### 方式二：手动安装

将本仓库内的文件直接复制到 Antigravity 全局插件目录即可：
```text
C:\Users\<你的用户名>\.gemini\config\plugins\antigravity-notify-hook\
├── plugin.json
├── hooks.json
└── scripts\
    ├── notify_hook.py
    └── toast_worker.py
```

---

## 🛠️ 环境要求

- **操作系统**：Windows 10 / Windows 11 (64 位)
- **Python 环境**：Python 3.8+（需加入系统环境变量 PATH）
- **IDE**：Google Antigravity IDE / Antigravity 2.0

---

## ⚙️ 个性化配置

如需微调样式或提示音，可直接修改 `scripts/toast_worker.py` 顶部的配置项：

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `ENABLE_SOUND` | `True` | 设为 `False` 可开启完全静音模式（仅保留视觉弹窗） |
| `w, h` | `270, 68` | 悬浮卡片的宽度与高度（像素） |
| `root.after(4000, ...)` | `4000` | 自动淡出消失的时间（毫秒，默认 4 秒） |

---

## 🗑️ 卸载

在 PowerShell 中执行：
```powershell
.\uninstall.ps1
```
或直接删除文件夹 `~/.gemini/config/plugins/antigravity-notify-hook`。

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源许可证 © 2026 phosugar
