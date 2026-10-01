---
id: screensaver
name: screensaver
summary: Windows 全螢幕輪播本機相片並播放本機音樂
state: archived
locations:
  - host: nitro
    path: C:\Users\brian\Downloads\10_projects\19_archive\screensaver
    role: source
status_source: inline
snapshot: summary
related: []
card_reviewed: 2026-09-24
---

## 用途
單檔 Python 螢幕保護：全螢幕播本機相片、輪播本機音樂，執行時降亮度並防止睡眠。工作區在 `19_archive`。

## 功能
- pygame 全螢幕輪播相片、結束手勢關閉 [ 未驗收]
- Windows Media Player 播音樂、降亮度、防休眠 [ 未驗收]
- PyInstaller 打包：README 提到 spec，repo 內未見該檔

## 結構與入口
- `screensaver.py`：唯一主程式
- 啟動：`python screensaver.py`（ARCHITECTURE：需 pygame、pywin32、screen_brightness_control）
- 導覽手冊：`PROJECT_GUIDE.html`（cursor-grok-4.6-medium 產生，2026-10-01；來源未逐條人工核對）

## 外部依賴
- 無雲端 API。執行依賴本機 Windows 與上述 Python 套件。無 `requirements.txt`。

## 禁區
- `my_photos/`、`my_music/`：個人媒體（`.gitignore`，目前 repo 根未見這兩夾）

## 給 AI 的注意事項
- 先讀 `ARCHITECTURE_for_VibeCoder.md`；素材目錄需自行準備，不要把個人媒體 commit 上去

## 現況
- 目標：封存的本機播放器
- 卡在：`19_archive`；最近 commit 為架構文件
- 下一步：待確認是否還要用
