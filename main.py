"""The Funniest 2030 Prediction in One Line — entry program (revision 1).

Writes one funny, realistic, wholesome one-line prediction about 2030
(at most 160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) and prints it. The line was picked from a 40-candidate pool
across ten premise clusters (service robots, transport, office,
smart home, school, grandparents/tech, dating, weather, pets,
health), prescreened with a local selector and ranked in a dual-judge
head-to-head tournament; each revision swaps in the next finalist,
champion last.
"""

import os

LINE = "In 2030 every meeting starts with the AI reading back last week's decisions, so 'quick sync' now takes 9 minutes and Gary finally reads the notes."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
