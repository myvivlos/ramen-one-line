import hashlib, os, sys
from pathlib import Path

RECIPE_TEXT = (
    "Fry 2 tbsp white miso in 1 tsp sesame oil until it smells like popcorn, "
    "add 1L water and 3 dried shiitake, simmer 15 min, boil fresh noodles 90 sec, "
    "top with soft egg, scallion and cold butter."
)
MIN_CHARS, MAX_CHARS, EXACT_BYTES = 1, 200, 193
EXACT_SHA256 = "fc49d4dcb804e1e63c684e0391f153eb9e2f923cec53a67fadfccea3b21fe7f1"


def resolve_entry_path() -> Path:
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def _check_line(s: str) -> None:
    if not s or s.strip() != s or "\n" in s or "\r" in s or len(s.splitlines()) != 1 or not (MIN_CHARS <= len(s) <= MAX_CHARS):
        raise ValueError("gate check failed")


def _check_raw(b: bytes) -> None:
    if len(b) != EXACT_BYTES or hashlib.sha256(b).hexdigest() != EXACT_SHA256:
        raise ValueError("sha256 mismatch")


def encode_and_check(recipe: str) -> bytes:
    """Validate gate bounds and sha256 before writing."""
    _check_line(recipe)
    raw = recipe.encode("utf-8", "strict")
    _check_raw(raw)
    return raw


def verify_written_entry(dest: Path, expected: bytes) -> None:
    """Re-read entry.txt and verify bytes, no newline, and gate."""
    got = dest.read_bytes()
    if got != expected or got.endswith((b"\n", b"\r")):
        raise ValueError("written bytes mismatch")
    _check_raw(got)
    _check_line(got.decode("utf-8", "strict"))


def main() -> int:
    try:
        dest = resolve_entry_path()
        raw = encode_and_check(RECIPE_TEXT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        verify_written_entry(dest, raw)
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"err: {exc}", file=sys.stderr)
        return 1
    print(f"ok: {dest} ({EXACT_BYTES}B, sha256={EXACT_SHA256})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
