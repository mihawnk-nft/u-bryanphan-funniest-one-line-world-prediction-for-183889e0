# Funniest One-Line World Prediction for 2030 — entry for
# u-bryanphan-funniest-one-line-world-prediction-for-183889e0 (make.fun).
# A program that writes exactly one funny, eerily plausible prediction
# about everyday life in 2030 to entry.txt (gate: UTF-8, 1-180 chars).
# Deterministic: the same bytes on every run, no randomness, no network,
# no I/O besides the single output file. Pure Python 3.13 stdlib.
#
# The line: AI agents already apply for jobs and screen candidates, so by
# 2030 the interview itself is two AIs negotiating while the human sits
# there as decoration — still hoping the oldest resume lie survives.
import os

LINE = (
    "In 2030, job interviews will be your AI negotiating with their AI "
    "while you smile on camera, praying yours remembered to lie about Excel."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
