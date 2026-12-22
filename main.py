import os

ENTRY = (
    "Sorry, I read your message in the shower with wet hands, composed a "
    "perfect reply in my head, and my brain filed it under sent, so for "
    "three days I have been checking my phone wondering why you were "
    "ignoring me."
)


def main():
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(entry)}")
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
