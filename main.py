import os
import sys

EXCUSE = (
    "I didn't knock your mug off; I filed the table's invoice with "
    "the floor, gravity didn't even read it, and your mug paid in pieces. "
    "My finder's fee is one tuna, payable immediately."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
