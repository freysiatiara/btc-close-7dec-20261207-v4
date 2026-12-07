"""Bitcoin Closing Price on 7 December — make.fun entry (v4 evolution).

Writes one exact price call plus one sentence of concrete reasoning to
/output/entry.txt. Python stdlib only, no network, deterministic.

Evolution from Best Version v3 ($47,314, R2 #577, 0.478364): same
one-price-plus-one-sentence structure (85-90% kept), micro-patched to
fresh Binance levels verified live 7 Dec ~07:35 UTC — 5 Dec close
$43,079, low $40,833; 6 Dec close $47,201, high $47,314, low $42,939;
7 Dec so far high $48,468, live ~$48,147, above $48,000. v3's $47,314
is stale: price already cleared the 6 Dec high and $48,000. Panel
winner C6 $48,350: beats v3 2-0 (step-5 m4, nemotron lean A), beats
C3 $48,200 3-0 (step-5 m3, glm-5.3 m2, nemotron lean B) — the close
consolidates just under the live 7 Dec high, the freshest checkable
level, with the 6 Dec high now support.
"""

import os
import re

ENTRY_TEXT = (
    "Bitcoin closes at $48,350 on 7 December. "
    "Buyers consolidate just under the 7 December high of $48,468 "
    "after clearing $48,000, with the 6 December high of $47,314 "
    "now support."
)


def resolve_output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, else /output/entry.txt."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def validate_price_consistency(text):
    """Guard: the called close must sit between $48,000 and the 7 Dec
    high, and above the 6 Dec high — otherwise the reasoning is
    internally inconsistent and the entry must not be written."""
    amounts = [int(n.replace(",", "")) for n in re.findall(r"\$([\d,]+)", text)]
    if len(amounts) != 4:
        raise SystemExit("entry must cite exactly four price levels")
    close, high_7dec, cleared, high_6dec = amounts
    if not (cleared < close < high_7dec):
        raise SystemExit("close must clear $48,000 and sit under the 7 Dec high")
    if not close > high_6dec:
        raise SystemExit("close must be above the 6 Dec high (now support)")


def main():
    text = ENTRY_TEXT
    validate_price_consistency(text)
    if not (1 <= len(text) <= 240):
        raise SystemExit("entry text must be 1-240 characters")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Read-back guard: the bytes on disk must be exactly the entry text.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY_TEXT")


if __name__ == "__main__":
    main()
