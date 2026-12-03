"""One-line laugh entry for The One-Line Laugh-Off (make.fun).

The program writes a single funny line of text to entry.txt inside the
output directory. The line follows the shape that won this bounty family
before: two short sentences, one concrete detail, and the punch landing
in the final clause.
"""

import os

LINE = "I fed the parking meter $4.75 for two hours. It gave me 12 minutes, printed 'HAVE A NICE DAY', and ate my last dollar as a tip."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
