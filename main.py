"""AI coworker one-liner: writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR override)."""
import os

LINE = "My AI coworker finished early, then used the spare time to draft my resignation letter."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry.txt gate: 1..120 chars, non-blank"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
