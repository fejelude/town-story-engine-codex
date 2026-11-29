"""Validate ordinary clip identifiers and keep writes inside the clips directory."""
import re
from pathlib import Path

CLIPS = Path(__file__).resolve().parent / "bounce" / "clips"
RESERVED = {"con", "prn", "aux", "nul"} | {
    f"{prefix}{n}" for prefix in ("com", "lpt") for n in range(1, 10)
}


def clip_dir(name, root=CLIPS):
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,79}", name):
        raise ValueError("Use a video name with lowercase letters, digits, underscores or hyphens.")
    if name in RESERVED:
        raise ValueError("That video name is reserved by Windows.")
    base = Path(root).absolute()
    if base.resolve() != base:
        raise ValueError("The clips directory must not be a symbolic link.")
    target = base / name
    if target.resolve() != target:
        raise ValueError("The clip must not be a symbolic link.")
    if target.is_dir():
        for child in target.rglob("*"):
            if child.is_symlink():
                raise ValueError("The clip contains a symbolic link; use a clean clip directory.")
    return str(target)
