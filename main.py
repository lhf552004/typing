import time
import pyautogui
import pyperclip
from pypinyin import lazy_pinyin

def chinese_to_pinyin_text(text):
    result = []

    for char in text:
        # 中文字符
        if '\u4e00' <= char <= '\u9fff':
            result.append(lazy_pinyin(char)[0])
            result.append(" ")
        # 换行保留
        elif char == "\n":
            result.append("\n")
        # 英文、数字、标点直接保留
        else:
            result.append(char)

    return "".join(result)

def type_like_human(text):
    print("请在 3 秒内点击到目标输入框，并确认当前输入法是中文拼音输入法...")
    time.sleep(3)

    pinyin_text = chinese_to_pinyin_text(text)

    for char in pinyin_text:
        if char == "\n":
            pyautogui.press("enter")
        else:
            pyautogui.write(char, interval=0.01)

    # 最后按一次空格，让输入法上屏
    pyautogui.press("space")

    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste()

    if not text.strip():
        print("剪贴板为空！先复制内容再运行。")
    else:
        type_like_human(text)