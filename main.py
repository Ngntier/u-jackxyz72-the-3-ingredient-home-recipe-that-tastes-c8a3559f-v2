import os

LINE = (
    "300g frozen peas, 10 mint leaves, 150g Greek yogurt: blister peas "
    "dry 4 min, blitz half hot with mint+yogurt to emerald silk, fold "
    "in rest\u2014sweet, smoky, luxe."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
