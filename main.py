import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8").rstrip("\n")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (here / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
