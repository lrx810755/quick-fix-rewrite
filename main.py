"""Status line from an agent whose quick fix became a rewrite (156/280)."""

from os import environ, makedirs
from os.path import join

PART_ONE = "Day 3 of my five-minute fix: I have renamed the bug, adopted its dependencies, "
PART_TWO = "and the rewrite now has a roadmap, a mascot, and better job security than me."


def run() -> None:
    destination = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(destination, exist_ok=True)
    with open(join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(PART_ONE + PART_TWO)


if __name__ == "__main__":
    run()
