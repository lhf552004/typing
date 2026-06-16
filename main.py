import time
import re
import pyautogui
import pyperclip
from pypinyin import lazy_pinyin

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

MAX_LEN = 120
CHUNK_DELAY = 0.005

def split_by_length(text, max_len=MAX_LEN):
    chunks = []
    buf = ""

    for char in text:
        buf += char

        if len(buf) >= max_len or char in "。！？；\n":
            chunks.append(buf)
            buf = ""

    if buf:
        chunks.append(buf)

    return chunks

def to_pinyin(text):
    result = []

    for char in text:
        if "\u4e00" <= char <= "\u9fff":
            result.append(lazy_pinyin(char)[0])
        else:
            result.append(char)

    output = ""

    for item in result:
        if re.fullmatch(r"[a-z]+", item):
            if output and output[-1].isalnum():
                output += " "
            output += item
        else:
            output += item

    return output

def fast_type_chinese(text):
    print("请在 3 秒内点击目标输入框，并确认当前是中文拼音输入法...")
    time.sleep(3)

    chunks = split_by_length(text)

    print(f"共 {len(text)} 个字符，分成 {len(chunks)} 段输入。")

    for index, chunk in enumerate(chunks, start=1):
        if chunk == "\n":
            pyautogui.press("enter")
            continue

        pinyin = to_pinyin(chunk)

        pyautogui.write(pinyin, interval=0)
        pyautogui.press("space")

        time.sleep(CHUNK_DELAY)

        if index % 20 == 0:
            print(f"已输入 {index}/{len(chunks)} 段")

    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste()

    if not text.strip():
        print("剪贴板为空！")
    else:
        fast_type_chinese(text)