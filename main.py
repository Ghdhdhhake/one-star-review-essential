# One-star review of Monday, for make.fun's "One-Star Review of
# Something Essential" contest. Writes the review to entry.txt in the
# output directory (MAKEFUN_OUTPUT_DIR, default /output).
import os

REVIEW = "Monday: one star, and that star is only there as a warning."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
