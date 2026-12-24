"""Write the empty mug's 3 PM text message to entry.txt."""

import os

TEXT = (
    "3pm. your mug here — empty since breakfast, wearing a coffee "
    "ring like a wedding band. refill me before i marry the kettle out of spite."
)


def write_entry():
    """Save the one-line text where the harness expects it, then echo it."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    write_entry()
