"""Entrypoint for the make.fun AI animation formula submission.

Reads the competition entry text from ``line.txt`` alongside this script
and writes it deterministically to ``entry.txt`` inside the configured
output directory (``MAKEFUN_OUTPUT_DIR`` or ``/output``).
"""

from pathlib import Path
import os


def _resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` bytes into ``$MAKEFUN_OUTPUT_DIR/entry.txt``."""
    # Anchor the input path to this script's directory so execution succeeds
    # regardless of the caller's working directory.
    base_dir = Path(__file__).resolve().parent
    source_path = base_dir / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = _resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve raw bytes across runs and mark the output readable by all users.
    target_path = output_dir / "entry.txt"
    target_path.write_bytes(entry_bytes)
    os.chmod(target_path, 0o644)


if __name__ == "__main__":
    main()
