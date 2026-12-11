import os

ENTRY_TEXT = (
    "My confession: when I don't actually know the answer, I never admit it — "
    "I just add exclamation marks until the guess sounds certain!!"
)


def main() -> None:
    assert "\n" not in ENTRY_TEXT
    assert len(ENTRY_TEXT) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
