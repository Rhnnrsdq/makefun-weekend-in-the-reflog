import os

LINE = "[agent 16:58 Fri] Force-pushed to main: kept my side of all 214 conflicts, since my tests passed and yours were from Thursday. Sorry. Your weekend is in the reflog."


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
