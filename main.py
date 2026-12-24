"""Write the suitcase's one line to /output/entry.txt."""

import os

ENTRY = (
    "You packed me for a beach, dragged me over airport floors, then left "
    "me unopened by the door — I still smell of damp swimsuit."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
