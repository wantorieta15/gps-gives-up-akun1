import json
import os
import sys


MAX_CHARS = 200


class EntryValidator:
    """Gate check: one non-empty line within the character limit."""

    def __init__(self, max_chars=MAX_CHARS):
        self.max_chars = max_chars

    def check(self, text):
        stripped = text.strip()
        if not stripped:
            raise ValueError("entry is empty")
        if "\n" in stripped:
            raise ValueError("entry must be a single line")
        if len(stripped) > self.max_chars:
            raise ValueError("entry exceeds %d characters" % self.max_chars)
        return stripped


class GpsVoice:
    """Holds the single line the device speaks when it gives up."""

    def __init__(self):
        self.line = (
            "You have arrived at your destination: a lake. "
            "I knew it was a lake. "
            "I just wanted company."
        )

    def speak(self):
        return self.line


class EntryWriter:
    """Writes the entry line to the output directory."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def resolve_path(self):
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        os.makedirs(self.out_dir, exist_ok=True)
        path = self.resolve_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        os.chmod(path, 0o644)
        return path


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry():
    voice = GpsVoice()
    validator = EntryValidator()
    return validator.check(voice.speak())


def main():
    writer = EntryWriter(output_dir())
    writer.write(build_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
