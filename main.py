import os

LINE = (
    "Sorry, I read it at a red light, nodded and said 'yeah, exactly' "
    "like we were on a call, then drove off convinced I'd replied."
)


def main():
    for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
