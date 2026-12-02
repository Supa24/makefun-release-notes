import os

LINE = "v41.0 — Rolled back 'early bedtime' for the 1,095th consecutive night; the 3 a.m. wake-up remains a feature, and the chair continues to moonlight as a wardrobe."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
