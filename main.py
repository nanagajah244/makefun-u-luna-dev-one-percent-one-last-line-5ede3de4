#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one dramatic final line from a smartphone at 1 percent battery."""

import os

ENTRY = "At 20% you said 'in a minute,' at 10% you scrolled on, and at 1% I'm dimming — that minute has a family now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
