"""Deterministic .skill and .zip archive creation."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import zipfile

from .validation import validate_skill


@dataclass(frozen=True)
class BuildResult:
    archives: tuple[Path, ...]
    checksums: dict[str, str]


def _skill_files(root: Path) -> tuple[Path, ...]:
    return tuple(
        path
        for path in sorted(root.rglob("*"))
        if path.is_file()
        and "__pycache__" not in path.parts
        and path.suffix not in {".pyc", ".pyo"}
    )


def _write_deterministic_archive(root: Path, destination: Path) -> None:
    with zipfile.ZipFile(destination, "w") as archive:
        for path in _skill_files(root):
            arcname = (Path(root.name) / path.relative_to(root)).as_posix()
            info = zipfile.ZipInfo(arcname, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


def _verify_archive(root: Path, archive_path: Path) -> None:
    expected = {
        (Path(root.name) / path.relative_to(root)).as_posix()
        for path in _skill_files(root)
    }
    with zipfile.ZipFile(archive_path) as archive:
        corrupt = archive.testzip()
        if corrupt is not None:
            raise ValueError(f"Archive CRC validation failed: {corrupt}")
        actual = set(archive.namelist())
        if actual != expected:
            missing = sorted(expected - actual)
            extra = sorted(actual - expected)
            raise ValueError(f"Archive content mismatch. Missing={missing}, extra={extra}")


def build_archives(root: Path, output_dir: Path) -> BuildResult:
    report = validate_skill(root)
    if not report.ok:
        details = "\n".join(f"- {error}" for error in report.errors)
        raise ValueError(f"Skill validation failed:\n{details}")

    output_dir.mkdir(parents=True, exist_ok=True)
    destinations = (
        output_dir / f"{root.name}.skill",
        output_dir / f"{root.name}.zip",
    )
    for destination in destinations:
        _write_deterministic_archive(root, destination)
        _verify_archive(root, destination)

    checksums = {
        path.name: sha256(path.read_bytes()).hexdigest()
        for path in destinations
    }
    return BuildResult(archives=destinations, checksums=checksums)
