import os
import random
import ctypes
import sys
import pygame
import win32com.client # 請確保已執行 pip install pywin32

# 嘗試導入亮度控制庫
try:
    import screen_brightness_control as sbc
except Exception:
    sbc = None

# --- Windows Media Player 後台播放邏輯 ---
class WMPPlayer:
    def __init__(self):
        try:
            # 建立 Windows Media Player 物件，避開記憶體不足問題
            self.player = win32com.client.Dispatch("WMPlayer.OCX")
            self.player.settings.volume = 40 
        except Exception as e:
            print(f"❌ 無法啟動 Windows Media Player: {e}")
            self.player = None

    def play(self, file_path):
        if self.player:
            abs_path = os.path.abspath(file_path)
            self.player.url = abs_path
            self.player.controls.play()
            return True
        return False

    def stop(self):
        if self.player:
            self.player.controls.stop()

# --- 系統工具 ---
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

def prevent_sleep_on():
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED)
    except Exception:
        pass

def prevent_sleep_off():
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    except Exception:
        pass

# --- 關鍵修改：指定新的資料夾路徑 ---
def get_base_dir():
    """自動偵測專案資料夾路徑，支援腳本與編譯後環境"""
    if hasattr(sys, '_MEIPASS'):
        # PyInstaller 打包後的執行路徑
        exe_dir = os.path.dirname(sys.executable)
        # 優先檢查當前目錄，若無則檢查上一層 (因為 exe 通常在 dist/ 下)
        if not os.path.isdir(os.path.join(exe_dir, "my_photos")):
            parent_dir = os.path.dirname(exe_dir)
            if os.path.isdir(os.path.join(parent_dir, "my_photos")):
                return parent_dir
        return exe_dir
    # 一般 Python 腳本執行路徑
    return os.path.dirname(os.path.abspath(__file__))

def list_files(directory, exts):
    if not os.path.isdir(directory):
        print(f"❌ 找不到目錄: {directory}，請確認資料夾是否存在。")
        return []
    files = []
    for root, _, filenames in os.walk(directory):
        for f in filenames:
            p = os.path.join(root, f)
            if os.path.splitext(p)[1].lower() in exts:
                files.append(p)
    return files

def fit_size(iw, ih, sw, sh):
    s = min(sw / float(iw), sh / float(ih))
    return max(1, int(iw * s)), max(1, int(ih * s))

def draw_image(screen, path, screen_size):
    try:
        img = pygame.image.load(path)
        img = img.convert()
        iw, ih = img.get_width(), img.get_height()
        nw, nh = fit_size(iw, ih, screen_size[0], screen_size[1])
        scaled = pygame.transform.smoothscale(img, (nw, nh))
        screen.fill((0, 0, 0))
        x = (screen_size[0] - nw) // 2
        y = (screen_size[1] - nh) // 2
        screen.blit(scaled, (x, y))
        pygame.display.flip()
    except Exception as e:
        print(f"顯示圖片出錯: {e}")

def reduce_brightness_to_half():
    """將螢幕亮度降至目前的一半"""
    if sbc is None:
        return {}
    original = {}
    try:
        monitors = sbc.list_monitors()
        for m in monitors:
            try:
                cur = sbc.get_brightness(display=m)
                val = int(cur[0]) if isinstance(cur, list) else int(cur)
                original[m] = val
                new_val = max(0, min(100, int(val * 0.5)))
                sbc.set_brightness(new_val, display=m)
            except Exception:
                continue
    except Exception:
        pass
    return original

def restore_brightness(original):
    if sbc is None:
        return
    for m, v in original.items():
        try:
            sbc.set_brightness(int(v), display=m)
        except Exception:
            pass

def main():
    prevent_sleep_on()
    pygame.init()
    
    # 設置全螢幕
    info = pygame.display.Info()
    screen_size = (info.current_w, info.current_h)
    screen = pygame.display.set_mode(screen_size, pygame.FULLSCREEN)
    pygame.mouse.set_visible(False)

    # 讀取檔案位置修改
    base_dir = get_base_dir()
    photos_dir = os.path.join(base_dir, "my_photos")
    music_dir = os.path.join(base_dir, "my_music")
    
    images = list_files(photos_dir, {".jpg", ".jpeg", ".png", ".bmp"})
    tracks = list_files(music_dir, {".mp3", ".wav"})

    random.shuffle(images)
    random.shuffle(tracks)

    # 亮度調整為一半
    brightness_original = reduce_brightness_to_half()

    # 初始化播放器
    wmp = WMPPlayer()

    # 事件設定
    CHANGE_PHOTO_EVENT = pygame.USEREVENT + 2
    pygame.time.set_timer(CHANGE_PHOTO_EVENT, 5000)

    # 初始播放
    img_index = 0
    if images:
        draw_image(screen, images[img_index], screen_size)
    
    music_index = 0
    if tracks:
        print(f"🎵 正在播放: {os.path.basename(tracks[music_index])}")
        wmp.play(tracks[music_index])
    
    # --- Debug: 找不到檔案時顯示提示 ---
    if not images or not tracks:
        font = pygame.font.SysFont("Microsoft JhengHei", 24)
        msg = f"找不到檔案! 照片數: {len(images)}, 音樂數: {len(tracks)}"
        path_msg = f"路徑: {base_dir}"
        text1 = font.render(msg, True, (255, 255, 0))
        text2 = font.render(path_msg, True, (200, 200, 200))
        screen.blit(text1, (50, 50))
        screen.blit(text2, (50, 90))
        pygame.display.flip()
        
    start_time = pygame.time.get_ticks()
    initial_mouse_pos = pygame.mouse.get_pos()
    running = True
    clock = pygame.time.Clock()

    while running:
        current_time = pygame.time.get_ticks()
        is_grace_period = (current_time - start_time) < 2000 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # 移動滑鼠或按鍵退出
            if not is_grace_period:
                if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                    running = False
                
                if event.type == pygame.MOUSEMOTION:
                    curr_pos = event.pos
                    dist = ((curr_pos[0]-initial_mouse_pos[0])**2 + (curr_pos[1]-initial_mouse_pos[1])**2)**0.5
                    if dist > 30: 
                        running = False

            if event.type == CHANGE_PHOTO_EVENT:
                if images:
                    img_index = (img_index + 1) % len(images)
                    draw_image(screen, images[img_index], screen_size)
        
        # 檢查播放狀態 (自動連播)
        if wmp.player and wmp.player.playState == 1: 
            music_index = (music_index + 1) % len(tracks)
            wmp.play(tracks[music_index])

        clock.tick(30)

    # 清理資源
    wmp.stop()
    restore_brightness(brightness_original)
    prevent_sleep_off()
    pygame.mouse.set_visible(True)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()