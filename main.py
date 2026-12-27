# Authored for the alarm-note entry: the clock owns the blame.
import os

ENTRY = (
    "Dear manager, blame me: I let Daniel sleep. 214 times since 2019 "
    "he hurled me at the wall at 7:00, so today I rang at 7:47 on "
    "purpose, and I will keep his mornings 47 minutes late."
)


def main():
    # Gate: /output/entry.txt 1 to 200 chars. Assert <=195, ASCII.
    assert 1 <= len(ENTRY) <= 195
    assert ENTRY.strip()
    ENTRY.encode("ascii")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
