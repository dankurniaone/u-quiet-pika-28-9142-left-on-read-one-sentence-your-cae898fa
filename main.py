import os

LINE = (
    "Sorry, I typed 'omg yes' under eggs and oat milk in my Notes app, "
    "so for two days I genuinely thought I'd replied and just forgotten the groceries."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "./output/entry.txt"])
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
