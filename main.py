import os

LINE = (
    "★★☆☆☆ At 2 a.m. he ate me standing over the sink because his "
    "only chair is buried under clean laundry from Tuesday — I'm "
    "the most put-together thing he owns."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
