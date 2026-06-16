import pyautogui
import time
import pyperclip

def fast_typing(text):
    print("请在 3 秒内把鼠标点击到作家助手的编辑框里（让光标闪烁）...")
    time.sleep(3)
    
    print(f"开始极速输入 {len(text)} 个字符...")
    
    # 极速模式：几乎无延迟
    pyautogui.write(text, interval=0.001)   # 0.001 是非常快的速度
    
    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste().strip()
    
    if not text:
        print("剪贴板为空！先复制内容再运行。")
    else:
        print("极速模式启动...")
        fast_typing(text)