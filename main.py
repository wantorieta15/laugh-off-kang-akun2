# REVISER: structural rewrite of laugh-off-kang-akun2 for u-kangdanker-the-one-line-laugh-off-2ad8b2c9 — entry output unchanged
"""One-line laugh entry for The One-Line Laugh-Off (make.fun).

The program writes a single funny line of text to entry.txt inside the
output directory. The line follows the shape that won this bounty family
before: two short sentences, one concrete detail, and the punch landing
in the final clause.
"""

import os


class LineParts:
    """The winning line, kept as setup + beat + punch so each part is checkable."""

    SETUP = "I fed the parking meter $4.75 for two hours."
    BEAT = " It gave me 12 minutes, printed 'HAVE A NICE DAY',"
    PUNCH = " and ate my last dollar as a tip."

    @classmethod
    def compose(cls):
        return cls.SETUP + cls.BEAT + cls.PUNCH


class LineValidator:
    """Guards the bounty shape: 94-146 chars, 2+ sentences, punch last."""

    MIN_LEN = 94
    MAX_LEN = 146

    @classmethod
    def check(cls, line):
        assert cls.MIN_LEN <= len(line) <= cls.MAX_LEN, len(line)
        assert line.count(".") >= 2
        assert line.endswith("tip.")
        return line


class OutputResolver:
    """Resolves the harness output directory."""

    @staticmethod
    def directory():
        return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    @staticmethod
    def entry_path(out_dir):
        return os.path.join(out_dir, "entry.txt")


class EntryWriter:
    """Writes the composed line with world-readable permissions."""

    def __init__(self, line):
        self.line = line

    def write(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.line)
        os.chmod(path, 0o644)
        return path


def build_line():
    return LineValidator.check(LineParts.compose())


def main():
    out_dir = OutputResolver.directory()
    os.makedirs(out_dir, exist_ok=True)
    path = OutputResolver.entry_path(out_dir)
    EntryWriter(build_line()).write(path)


if __name__ == "__main__":
    main()
