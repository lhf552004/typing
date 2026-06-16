import time
import pyperclip
from Quartz import (
    CGEventCreateKeyboardEvent,
    CGEventKeyboardSetUnicodeString,
    CGEventPost,
    kCGHIDEventTap,
)

def type_unicode_char(char):
    event_down = CGEventCreateKeyboardEvent(None, 0, True)
    CGEventKeyboardSetUnicodeString(event_down, len(char), char)
    CGEventPost(kCGHIDEventTap, event_down)

    event_up = CGEventCreateKeyboardEvent(None, 0, False)
    CGEventKeyboardSetUnicodeString(event_up, len(char), char)
    CGEventPost(kCGHIDEventTap, event_up)

def fast_type_unicode(text, interval=0.005):
    print("请在 3 秒内点击到编辑框里，让光标闪烁...")
    time.sleep(3)

    for char in text:
        type_unicode_char(char)
        time.sleep(interval)

    print("输入完成！")

if __name__ == "__main__":
    text = pyperclip.paste().strip()

    if not text:
        print("剪贴板为空！先复制内容再运行。")
    else:
        fast_type_unicode(text)