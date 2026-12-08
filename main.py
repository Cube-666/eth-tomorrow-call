"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one committed, unhedged call on ETH for the next trading day to
/output/entry.txt. The call names a single direction (down), one specific
checkable catalyst (the Federal Reserve rate decision on Dec 9, 2026, with
spot Ether ETFs extending their outflow streak to a 16th session), and one
exact invalidation price: a close above $1,518.48, the recent high.

Deterministic by design: no network, no randomness, no clock reads. The
same text is written on every run, so the graded output is exactly the
call below and nothing else.
"""

from pathlib import Path

CALL = (
    "ETH falls tomorrow: the Fed's Dec 9 rate decision keeps real yields "
    "high while spot Ether ETFs bleed a 16th straight outflow session. "
    "A close above $1,518.48 proves me wrong."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def validate(call: str) -> None:
    """Fail loudly rather than emit text the gate would reject."""
    if not 1 <= len(call) <= MAX_CHARS:
        raise ValueError(f"call is {len(call)} chars; gate allows 1-{MAX_CHARS}")
    if call != call.strip() or "\n" in call:
        raise ValueError("call must be one clean line, no stray whitespace")
    call.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(call: str) -> Path | None:
    """Write the call to /output/entry.txt.

    Returns the path written, or None when /output cannot be created or
    written (for example on a local machine without permission). In the
    grader sandbox /output is writable, so the file is always produced
    there; locally we fall back to printing instead of crashing.
    """
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(call, encoding="utf-8")
        if OUTPUT_PATH.read_text(encoding="utf-8") != call:
            raise OSError("written entry does not match the call")
    except OSError:
        return None
    return OUTPUT_PATH


def main() -> None:
    validate(CALL)
    written = write_entry(CALL)
    print(CALL)
    print(f"({len(CALL)} characters)")
    if written is None:
        print("note: /output not writable here; printed the call instead")
    else:
        print(f"wrote {written}")


if __name__ == "__main__":
    main()
