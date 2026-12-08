import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("At standup he was blocked three days;")
    parts.append("my log shows the blocker was")
    parts.append("his own approval, opened 11 times,")
    parts.append("approved by no one, including him.")
    return " ".join(parts)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
