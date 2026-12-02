# Late Line, Big Laugh — one-line late-for-work excuse entry.
import os

ENTRY_TEXT = "Sorry I'm late — my toddler hid my car keys in the freezer and ransomed them for three cookies."
assert 1 <= len(ENTRY_TEXT) <= 140
assert ENTRY_TEXT.strip() == ENTRY_TEXT and "\n" not in ENTRY_TEXT

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
