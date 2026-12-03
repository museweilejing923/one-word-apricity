"""Apricity: the warmth of the sun in winter, in one word."""
import os, sys
ENTRY = "Apricity"
MAX_LEN = 280
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def word_count(line):
    """Count whitespace-separated words in the entry."""
    return len(line.split())
def validate_shape(line):
    """Check the entry fits the gate shape."""
    if line.strip() == "": reject("word is blank")
    if len(line) > MAX_LEN: reject(f"word runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("word carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("word is not encodable as UTF-8")
def validate_voice(line):
    """Check the entry is exactly one real word."""
    count = word_count(line)
    if count != 1: reject(f"entry must be exactly one word, found {count}")
    if not str.isalpha(line): reject(f"word must be letters only, no punctuation: {line!r}")
    if line != line.strip(): reject("word carries edge whitespace")
    if any(ch.isspace() for ch in line): reject("word carries internal whitespace")
def check_entry(line):
    """Run every one-word check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
