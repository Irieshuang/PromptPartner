"""Skill document loading and Markdown link discovery."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


class SkillFormatError(ValueError):
    """Raised when SKILL.md cannot be parsed."""


@dataclass(frozen=True)
class SkillDocument:
    root: Path
    metadata: dict[str, str]
    body: str
    text: str

    @property
    def name(self) -> str:
        return self.metadata.get("name", "")

    @property
    def line_count(self) -> int:
        return len(self.text.splitlines())

    def relative_links(self) -> tuple[str, ...]:
        links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", self.body)
        return tuple(
            link.strip().split("#", 1)[0]
            for link in links
            if link.strip()
            and not re.match(r"^(?:[a-z][a-z0-9+.-]*:|#|/)", link.strip(), re.IGNORECASE)
        )


def load_skill(root: Path) -> SkillDocument:
    skill_file = root / "SKILL.md"
    if not skill_file.is_file():
        raise SkillFormatError(f"Missing required file: {skill_file}")

    text = skill_file.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise SkillFormatError("SKILL.md must start with YAML frontmatter (---).")

    try:
        end = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration as exc:
        raise SkillFormatError("YAML frontmatter has no closing --- marker.") from exc

    metadata: dict[str, str] = {}
    for line_number, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator or not key.strip() or not value.strip():
            raise SkillFormatError(f"Invalid frontmatter at line {line_number}: {line}")
        key = key.strip()
        if key in metadata:
            raise SkillFormatError(f"Duplicate frontmatter key: {key}")
        metadata[key] = value.strip()

    body = "\n".join(lines[end + 1 :])
    return SkillDocument(root=root, metadata=metadata, body=body, text=text)
