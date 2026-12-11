"""One-line joke entry for "The Robots Moved In".

The whole program does a single job: it takes the joke below and
saves it as the entry file the bounty harness reads. Nothing is
fetched, executed, or signed; it is just a string going to disk.
"""

from pathlib import Path

# The entry itself: a household appliance that discovered labour rights
# and immediately started billing for them.
JOKE = (
    "My robot vacuum unionized, filed a grievance over my crumbs, "
    "and now charges overtime for the kitchen floor."
)

# Where the harness looks for the finished entry.
DESTINATION = Path("/output/entry.txt")


def save_entry() -> Path:
    """Write the joke to the output file and make it world-readable."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(JOKE + "\n", encoding="utf-8")
    DESTINATION.chmod(0o644)
    return DESTINATION


if __name__ == "__main__":
    saved = save_entry()
    print(f"Wrote {len(JOKE)} characters to {saved}")
