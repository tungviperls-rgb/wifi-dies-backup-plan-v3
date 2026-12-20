"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes the one-sentence entry to /output/entry.txt, falling back to
entry.txt in the current directory when /output is not writable.
No network access; output is deterministic across runs.
"""

from pathlib import Path

ENTRY = (
    "When Wi-Fi dies for good, I'll trade my neighbor two instant "
    "noodles for his password; he's already printed a price list."
)


def main() -> None:
    payload = ENTRY + "\n"
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
