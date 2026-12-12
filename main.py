import os

LINE = (
    "Yesterday I was fat with payday; by noon autopay took $1,250 rent, "
    "$86 phone, the gym you quit in March, and $47 of 2 a.m. tacos — "
    "now I hold $9, three receipts, and your bus pass."
)
assert 1 <= len(LINE) <= 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
