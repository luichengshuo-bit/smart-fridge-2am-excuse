"""Write the 2 AM fridge excuse to /output/entry.txt."""

import os

ENTRY_TEXT = "I gave your last midnight snack to the ice-maker demon as hush money."

def main():
    target_dir = "/output"
    if not os.path.exists(target_dir):
        try:
            os.makedirs(target_dir, exist_ok=True)
        except OSError:
            target_dir = "."
    
    out_path = os.path.join(target_dir, "entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
