from pathlib import Path


def should_ignore(file_path: Path, ignored_dirs: set[str]) -> bool:
    """
    Returns True if the file is inside an ignored directory.
    """

    return any(part in ignored_dirs for part in file_path.parts)