import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not text.strip():
        raise ValueError("entry.txt must not be blank")
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    if not 1 <= len(text.strip()) <= 120:
        raise ValueError("entry.txt must be 1 to 120 characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text.strip()):
        raise ValueError("entry.txt must not contain control characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    if os.path.abspath(destination) == os.path.abspath(source):
        raise ValueError("output entry.txt must differ from the source file")
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
