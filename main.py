"""Entry for 'The Funniest Did You Run the Tests? Excuse'.

Writes one short line: the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no.
"""

import os
from pathlib import Path

TEXT = "I ran pytest -k 'definitely_passing'. Zero collected, zero failed. Technically a 100% pass rate."

# The gate allows 1-140 characters; fail loudly instead of shipping a bad line.
assert 1 <= len(TEXT) <= 140, f"entry is {len(TEXT)} chars, gate allows 1-140"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
