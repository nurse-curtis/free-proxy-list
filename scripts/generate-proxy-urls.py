#!/usr/bin/env python3
"""Generate scheme-prefixed proxy lists from protocols/*.txt."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOCOLS_DIR = ROOT / "protocols"
OUTPUT_DIR = PROTOCOLS_DIR / "urls"

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sources = sorted(PROTOCOLS_DIR.glob("*.txt"))
    expected_outputs = set()

    for source in sources:
        output = OUTPUT_DIR / source.name
        expected_outputs.add(output)
        scheme = source.stem

        proxies = [
            line.strip()
            for line in source.read_text().splitlines()
            if line.strip()
        ]
        urls = [f"{scheme}://{proxy}" for proxy in proxies]

        output.write_text(
            "\n".join(urls) + ("\n" if urls else "")
        )
        print(
            f"Generated {output.relative_to(ROOT)} "
            f"({len(urls)} entries)"
        )

    for output in OUTPUT_DIR.glob("*.txt"):
        if output not in expected_outputs:
            output.unlink()
            print(f"Removed stale {output.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
