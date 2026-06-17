# Typing

A macOS Python tool for simulating fast Chinese typing from clipboard text.

This project is designed for cases where you do **not** want to paste text directly, but instead want to simulate manual keyboard typing. It converts Chinese text from the clipboard into pinyin, then uses the active Chinese input method on macOS to type the content into the focused text field.

## Features

* Read Chinese text from the clipboard
* Convert Chinese characters to pinyin
* Simulate keyboard typing with `pyautogui`
* Support long Chinese text input
* Adjustable typing speed
* Adjustable chunk size for balancing speed and stability
* Works with macOS Chinese pinyin input method

## Requirements

* macOS
* Python 3.10 or newer
* Poetry
* Chinese pinyin input method enabled on macOS

## Installation

Clone or open the project folder, then install dependencies with Poetry:

```bash
poetry install
```

If `pypinyin` is not installed yet, add it:

```bash
poetry add pypinyin
```

The project requires Python 3.10 but should restrict the Python version to below Python 4:

```toml
requires-python = ">=3.10,<4"
```

## macOS Permissions

Before running the script, make sure the app that runs Python has accessibility permission.

Open:

```text
System Settings → Privacy & Security → Accessibility
```

Allow the terminal or editor you use, for example:

* Terminal
* iTerm
* VS Code
* PyCharm
* Python

You may also need to enable:

```text
System Settings → Privacy & Security → Input Monitoring
```

for the same application.

## Usage

1. Copy the Chinese text you want to type.
2. Switch macOS input method to Chinese pinyin.
3. Run the script.
4. Within 3 seconds, click the target text box.
5. The script will simulate typing the pinyin and let the input method convert it to Chinese.

Example:

```bash
poetry run python src/typing/main.py
```

## Speed Tuning

You can adjust these two values:

```python
MAX_LEN = 150
CHUNK_DELAY = 0.003
```

For faster typing, try:

```python
MAX_LEN = 200
CHUNK_DELAY = 0
```

For better stability, try:

```python
MAX_LEN = 100
CHUNK_DELAY = 0.01
```

If the input method misses characters, converts text incorrectly, or becomes slow, reduce `MAX_LEN` and increase `CHUNK_DELAY`.

## Important Notes

This tool does not directly type Chinese Unicode characters.

Instead, it simulates manual typing:

```text
Chinese text → pinyin → keyboard input → Chinese input method conversion
```

Because the script relies on the Chinese input method, the final output may not always be 100% accurate. This is normal for pinyin-based simulated typing, especially with long text, rare words, or words with multiple pronunciations.

For 100% accurate input, clipboard paste is more reliable. For realistic manual typing simulation, this pinyin-based method is the correct approach.

## Troubleshooting

### The script types pinyin instead of Chinese

Make sure the macOS input method is set to Chinese pinyin before running the script.

### Nothing is typed

Check macOS permissions:

```text
System Settings → Privacy & Security → Accessibility
```

Allow your terminal, editor, or Python runtime.

### The typing is too slow

Increase `MAX_LEN` and reduce `CHUNK_DELAY`.

Example:

```python
MAX_LEN = 200
CHUNK_DELAY = 0
```

### The input is unstable or missing characters

Reduce the chunk size:

```python
MAX_LEN = 80
CHUNK_DELAY = 0.01
```

### The output Chinese is not exactly the same as the original text

This happens because the script uses pinyin and depends on the input method's candidate selection. Chinese has many homophones, so the input method may choose a different character or phrase.

## Safety

`pyautogui.FAILSAFE` is enabled. If something goes wrong, move your mouse quickly to the top-left corner of the screen to stop the script.

```python
pyautogui.FAILSAFE = True
```

## License

This project is for personal automation and testing use.
