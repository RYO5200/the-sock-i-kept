import os

LINE = (
    "I didn't eat your left argyle sock; I promoted it to filter duty — "
    "you haven't cleaned mine since the warranty expired, so I hired help."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert not (LINE.startswith('"') and LINE.endswith('"'))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
