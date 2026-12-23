# SPDX-License-Identifier: MIT
"""One-line excuse from an elevator that stopped between floors."""

LINE = (
    "I stopped between 7 and 8 because the man in 7B keeps propping "
    "my door open with his foot, so today he can hold the silence open too."
)


def main() -> None:
    import os

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
