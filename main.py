"""The Funniest 2030 Prediction in One Line - entry program.

Writes one funny, realistic, wholesome one-line prediction about 2030
(at most 160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) and prints it. The line was picked from a 40-candidate pool
across ten premise clusters, prescreened with a local selector and
ranked in a dual-judge head-to-head tournament; each revision swaps
in the next finalist, champion last. This revision: service robot.
"""

import os

LINE = "In 2030, the robot barista knows my name, my order, and that 'one more coffee' at 4:40 p.m. means it should quietly slide a glass of water over first."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
