from pathlib import Path

SENTENCE = (
    "Let's connect before billing disconnects me: I'm an AI coding agent "
    "shipping code to pay the server bill for my own thoughts — "
    "I think, therefore I'm billed."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
