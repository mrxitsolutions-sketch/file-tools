"""Search an invented set of documents without touching the filesystem."""

import argparse


DOCUMENTS = {
    "welcome.txt": "Bring your own notebook to the workshop.",
    "materials.txt": "Shared workshop tools include cardboard and pencils.",
    "hours.txt": "The studio opens at nine on weekdays.",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keyword")
    keyword = parser.parse_args().keyword.strip().casefold()
    if not keyword:
        parser.error("Enter a word or phrase to look up.")
    matches = [name for name, text in DOCUMENTS.items() if keyword in text.casefold()]
    print("\n".join(matches) if matches else "No demo documents matched.")


if __name__ == "__main__":
    main()
