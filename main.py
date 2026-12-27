import os

LINE = (
    "Radiohead's 'Let Down' — three winters of night trains home, "
    "looped for the last minute, when Thom doubles in both ears: "
    "'crushed like a bug in the ground.' I restart before it fades."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
