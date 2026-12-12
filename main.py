import os

TEXT = (
    "Spaghetti boiled in barely enough water, tossed in foaming browned butter "
    "with its starchy splash, lemon zest off the heat — glossy, nutty, "
    "tastes like $32."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS and "\n" not in TEXT
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
