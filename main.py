"""The Morning Commute

I considered Priorities, where the umbrella saves a straw wrapper, and
Basic Coverage, where staying dry costs an extra $3.99. The Morning Commute
won because the umbrella's failure becomes an act of loyalty that exposes
the commuter's lie.

Revision note — I saved "as you'd told her you were" for the last beat
so the reader discovers why the umbrella had to break just as the boss arrives.
"""

import os
from pathlib import Path


ENTRY = (
    "When your boss stepped off the bus, we had three seconds to get you "
    "as wet as you'd told her you were."
)
assert 0 < len(ENTRY) <= 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters — three seconds, fully drenched, story checks out")


if __name__ == "__main__":
    main()
