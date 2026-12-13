"""Write the one-line excuse entry to /output/entry.txt.

Stdlib only. The line is validated against the gate (UTF-8 text,
1-300 characters, a single line, not only whitespace) before writing.
Only the contents of /output are cleaned, never the directory itself.
"""

import os
import shutil

LINE = (
    "I added a 400-line config so 'hello world' could change without "
    "a code change; now it needs a YAML edit, schema bump, snapshot "
    "update, docs PR, and a deploy."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 300:
        raise ValueError("entry must be 1-300 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable
    return text


def clean_output_contents(directory):
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    line = validate(LINE)
    clean_output_contents(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Re-read and re-validate exactly what landed on disk.
    with open(OUTPUT_FILE, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written entry does not match the validated line")
    validate(written)


if __name__ == "__main__":
    main()
