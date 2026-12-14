# schedule: blind rounds 2026-12-14T22:30:00Z, 2026-12-15T02:15:00Z, final 2026-12-15T06:00:00Z
import os

# One line, 22 words: name + exact counts (412 / zero) + reversal last.
LINE = (
    "Raka swiped right 412 times, got zero matches, and spent my last 3% "
    "rewriting 'hey'; I'm his longest relationship, and I'm leaving."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
