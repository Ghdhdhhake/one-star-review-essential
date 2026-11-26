# One-star review of Monday, for make.fun's "One-Star Review of
# Something Essential" contest. Writes the review to entry.txt in the
# output directory (MAKEFUN_OUTPUT_DIR, default /output).
#
# Contest gate: the entry must be a single line of 1-160 characters --
# a deadpan one-star review of an everyday essential. The review below
# is one line of 59 characters, no trailing newline.
import os

REVIEW = "Monday: one star, and that star is only there as a warning."


def main():
    assert "\n" not in REVIEW and 1 <= len(REVIEW) <= 160, "entry must be a single line of 1-160 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
