"""Locate numbered A-scan files for Marimo's live B-scan dashboard."""

import re
from pathlib import Path

from gprMax.toolboxes.Utilities.outputfiles_trace import discover_files

_NUMBERED_TRACE = re.compile(r"^(.+?)(\d+)\.h5$")


def discover_bases(directory: str) -> dict[str, int]:
    """Infer candidate prefixes when the user did not supply one."""
    if not directory or not Path(directory).is_dir():
        return {}
    bases: dict[str, int] = {}
    for path in Path(directory).glob("*.h5"):
        if not path.is_file() or "merged" in path.name.lower():
            continue
        match = _NUMBERED_TRACE.fullmatch(path.name)
        if match:
            prefix = match[1]
            bases[prefix] = bases.get(prefix, 0) + 1
    return bases


def find_trace_files(directory: str, base: str) -> list[tuple[int, Path]]:
    """Interpret digits after the known prefix as the run number."""
    if not directory or not base or Path(base).name != base or not Path(directory).is_dir():
        return []
    matches = []
    for path in discover_files(str(Path(directory) / base)):
        suffix = path.stem[len(base) :]
        if path.is_file() and suffix.isdecimal():
            matches.append((int(suffix), path))
    return matches
