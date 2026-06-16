import pyautogui
import time
import pyperclip
import random

def stable_fast_typing(text):
    print("请在 4 秒内点击到作家助手编辑框...")
    time.sleep(4)
    
    print(f"开始稳定输入 {len(text)} 个字符...")
    
    for char in text:
        pyautogui.write(char, interval=0.008)   # 关键：调到 0.008~0.015
        
        # 每50个字符稍微停顿一下，避免输入法和 App 卡死
        if random.random() < 0.02:  
            time.sleep(0.1)
    
    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste()
    stable_fast_typing(text)