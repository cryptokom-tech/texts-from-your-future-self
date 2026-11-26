TEXT = (
    "hey, future you. that duck photo in the group chat? delete it. "
    "in 2036 it's Exhibit A, the duck has a lawyer, and somehow "
    "we're the flight risk."
)


def check_gate(text):
    if not 1 <= len(text) <= 200:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not check_gate(TEXT):
        raise SystemExit(1)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
