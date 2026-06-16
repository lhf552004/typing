import time
import pyautogui
import pyperclip
from pypinyin import lazy_pinyin

def to_pinyin_sentence(sentence):
    result = []

    for char in sentence:
        if '\u4e00' <= char <= '\u9fff':
            result.append(lazy_pinyin(char)[0])
            result.append(" ")
        else:
            result.append(char)

    return "".join(result)

def split_sentences(text):
    sentences = []
    buf = ""

    for char in text:
        buf += char
        if char in "。！？；\n":
            sentences.append(buf)
            buf = ""

    if buf:
        sentences.append(buf)

    return sentences

def type_chinese_like_human(text):
    print("请在 3 秒内点击目标输入框，并切换到中文拼音输入法...")
    time.sleep(3)

    sentences = split_sentences(text)

    for sentence in sentences:
        if sentence == "\n":
            pyautogui.press("enter")
            continue

        pinyin = to_pinyin_sentence(sentence)

        for char in pinyin:
            if char == "\n":
                pyautogui.press("enter")
            else:
                pyautogui.write(char, interval=0.01)

        pyautogui.press("space")
        time.sleep(0.1)

    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste()

    if not text.strip():
        print("剪贴板为空！")
    else:
        type_chinese_like_human(text)