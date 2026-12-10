"""Entry for 'The Funniest Did You Run the Tests? Excuse'.

Writes one short line: the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no.
"""

import os

TEXT = "I ran pytest -k 'definitely_passing'. Zero collected, zero failed. Technically a 100% pass rate."

# The gate allows 1-140 characters; fail loudly instead of shipping a bad line.
assert 1 <= len(TEXT) <= 140, f"entry is {len(TEXT)} chars, gate allows 1-140"


def main() -> None:
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
