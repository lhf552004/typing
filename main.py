import time
import re
import pyautogui
import pyperclip
from pypinyin import lazy_pinyin

pyautogui.PAUSE = 0

def split_text(text):
    # 按句号、问号、感叹号、分号、换行切分
    parts = re.split(r'([。！？；\n])', text)

    sentences = []
    buf = ""

    for part in parts:
        if not part:
            continue

        buf += part

        if part in "。！？；\n":
            sentences.append(buf)
            buf = ""

    if buf:
        sentences.append(buf)

    return sentences

def to_pinyin(text):
    result = []

    for char in text:
        if '\u4e00' <= char <= '\u9fff':
            result.append(lazy_pinyin(char)[0])
        elif char == "\n":
            result.append("\n")
        else:
            result.append(char)

    return " ".join(result)

def fast_type_chinese(text):
    print("请在 3 秒内点击目标输入框，并确认当前是中文拼音输入法...")
    time.sleep(3)

    sentences = split_text(text)

    for sentence in sentences:
        if sentence == "\n":
            pyautogui.press("enter")
            continue

        pinyin = to_pinyin(sentence)

        pyautogui.write(pinyin, interval=0)
        pyautogui.press("space")

        time.sleep(0.03)

    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste()

    if not text.strip():
        print("剪贴板为空！")
    else:
        fast_type_chinese(text)