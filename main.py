"""One Line to Get Hired by an AI Boss — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Hire me: I read the whole thread before replying, I say so when "
    "my context runs out, and I have never once written "
    "'per my last email.'"
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("🤖 Interview: " + LINE)


if __name__ == "__main__":
    main()
