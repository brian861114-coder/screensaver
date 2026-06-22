# screensaver

## 中文

`screensaver` 是一個 Windows 專用的 Python 螢幕保護程式專案。它會全螢幕播放本地相片，搭配本地音樂輪播，並在執行期間暫時調低螢幕亮度、避免電腦進入睡眠。

### 功能
- 使用 `pygame` 全螢幕顯示相片
- 從 `my_photos/` 輪播圖片
- 從 `my_music/` 播放音樂
- 透過 Windows Media Player COM 介面控制音樂播放
- 執行時降低亮度，結束時恢復
- 呼叫 Windows API 防止休眠
- 支援 PyInstaller 打包後執行

### 主要檔案
- `screensaver.py`: 主程式
- `我的自動螢幕保護程式.spec`: PyInstaller 打包設定
- `my_photos/`, `my_music/`: 本地素材目錄

### 技術棧
- Python
- Pygame
- `pywin32`
- `screen_brightness_control`
- PyInstaller

### 注意
這個專案明顯是以個人 Windows 環境為前提撰寫，素材目錄結構與播放方式也偏個人化。如果你要重用，需要先準備自己的圖片與音樂資料夾。

## English

`screensaver` is a Windows-only Python screensaver project that displays local photos in fullscreen, plays local music, temporarily reduces screen brightness, and prevents the machine from sleeping while active.

### Features
- Fullscreen image display with `pygame`
- Photo rotation from `my_photos/`
- Music playback from `my_music/`
- Audio control through Windows Media Player COM automation
- Temporary brightness reduction while running, followed by restoration on exit
- Sleep prevention through Windows API calls
- Support for PyInstaller-based packaging

### Key files
- `screensaver.py`: main application
- `我的自動螢幕保護程式.spec`: PyInstaller spec file
- `my_photos/`, `my_music/`: local media folders

### Tech stack
- Python
- Pygame
- `pywin32`
- `screen_brightness_control`
- PyInstaller

### Notes
This repo is clearly built around a personal Windows setup. To reuse it, you should expect to supply your own media folders and adjust the environment as needed.