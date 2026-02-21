import pyperclip
import time

# Maximum number of clipboard entries to keep
MAX_HISTORY = 20

# List to store clipboard history
clipboard_history = []

def add_to_history(text):
    """
    Add new clipboard text to history.
    Keeps only the last MAX_HISTORY entries.
    """
    if text and (not clipboard_history or text != clipboard_history[-1]):
        clipboard_history.append(text)
        if len(clipboard_history) > MAX_HISTORY:
            clipboard_history.pop(0)

def show_history():
    """
    Print clipboard history with index numbers.
    """
    print("\nClipboard History:")
    for i, item in enumerate(clipboard_history, start=1):
        print(f"{i}: {item[:150]}{'...' if len(item) > 50 else ''}")

def copy_from_history(index):
    """
    Copy a selected item back to clipboard.
    """
    if 1 <= index <= len(clipboard_history):
        pyperclip.copy(clipboard_history[index - 1])
        print(f"Copied entry {index} back to clipboard.")
    else:
        print("Invalid index.")

if __name__ == "__main__":
    print("📋 Clipboard Manager running... Press Ctrl+C to stop.")
    try:
        last_text = ""
        while True:
            text = pyperclip.paste()
            if text != last_text:
                add_to_history(text)
                last_text = text
                show_history()
            time.sleep(1)  # check every second
    except KeyboardInterrupt:
        print("\nStopped Clipboard Manager.")
