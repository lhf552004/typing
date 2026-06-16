import pyautogui
import time
import pyperclip

def fast_typing(text):
    print("请在 3 秒内把鼠标点击到编辑框里（让光标闪烁）...")
    time.sleep(3)
    
    chunk_size = 300
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i+chunk_size]
        pyautogui.write(chunk, interval=0.001)
        time.sleep(0.1)   # 每段之间小停顿，避免App卡
    
    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste().strip()
    
    if not text:
        print("剪贴板为空！先复制内容再运行。")
    else:
        print("极速模式启动...")
        fast_typing(text)