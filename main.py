"""Write the last-cookie excuse to /output/entry.txt."""

import os

TEXT = "Grandma spelled my sister's name right in icing. Mine said 'Jhon.' I ate hers. The ranking remains unconfirmed."


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
