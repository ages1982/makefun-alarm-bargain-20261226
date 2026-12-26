"""Write the entry text."""
import os

TEXT = "Hit snooze for me and I'll forgive you, rise early tomorrow, and never again set you for a time I knew was a lie at midnight."
assert 1 <= len(TEXT) <= 160

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
