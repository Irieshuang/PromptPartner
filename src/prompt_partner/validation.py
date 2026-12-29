"""Structural and behavioral-contract validation for the skill."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re

from .skill import SkillFormatError, load_skill


REQUIRED_CORE_RULES = (
    "不凭常识替用户决定",
    "未纳入正式提示词",
    "优先一轮一个主问题",
    "用户要求不提问或立即生成",
    "已排除内容不得重新混入后续版本",
    "不要借“优化”改变原意",
    "适用于任意领域和任务类型",
    "不是支持列表",
    "面对组合任务",
    "默认以一句与任务匹配的身份开场",
    "用户只调用或启动本 Skill",
)

REQUIRED_EXAMPLES = (
    "游戏网站",
    "公众号",
    "采用第 1 条",
    "不要再问了",
    "产品说明",
    "学钢琴",
    "组合任务",
    "咖啡品鉴",
    "你是一名擅长向职场新人解释技术变化的资深中文专栏作者。",
)

REQUIRED_GUIDES = (
    "按任务动作选择澄清重点",
    "为任意领域现场建立路径",
    "常见领域模式（非穷尽）",
    "专业与高风险任务",
    "组合任务与陌生领域",
)

FORBIDDEN_SKILL_DOCS = {
    "README.md",
    "INSTALLATION_GUIDE.md",
    "QUICK_REFERENCE.md",
    "CHANGELOG.md",
}


@dataclass(frozen=True)
class ValidationReport:
    errors: tuple[str, ...] = field(default_factory=tuple)
    warnings: tuple[str, ...] = field(default_factory=tuple)

    @property
    def ok(self) -> bool:
        return not self.errors


def validate_skill(root: Path) -> ValidationReport:
    errors: list[str] = []
    warnings: list[str] = []

    try:
        document = load_skill(root)
    except (OSError, UnicodeError, SkillFormatError) as exc:
        return ValidationReport(errors=(str(exc),))

    if set(document.metadata) != {"name", "description"}:
        errors.append("Frontmatter must contain exactly the keys: name, description.")

    name = document.name
    if name != root.name:
        errors.append(f"Skill name '{name}' must match directory name '{root.name}'.")
    if len(name) >= 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append("Skill name must be lowercase hyphen-case and shorter than 64 characters.")

    description = document.metadata.get("description", "")
    if len(description) < 80:
        errors.append("Description is too short to explain both purpose and triggers.")
    if document.line_count >= 500:
        errors.append("SKILL.md must remain below 500 lines.")

    links = document.relative_links()
    if not links:
        warnings.append("SKILL.md has no relative reference links.")
    for link in links:
        target = (root / link).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            errors.append(f"Reference escapes the skill directory: {link}")
            continue
        if not target.is_file():
            errors.append(f"Referenced file does not exist: {link}")

    for rule in REQUIRED_CORE_RULES:
        if rule not in document.text:
            errors.append(f"Missing required behavioral rule: {rule}")

    for forbidden in sorted(FORBIDDEN_SKILL_DOCS):
        if any(path.name == forbidden for path in root.rglob("*")):
            errors.append(f"Non-runtime documentation must stay outside the skill: {forbidden}")

    examples_path = root / "references" / "examples.md"
    if examples_path.is_file():
        examples = examples_path.read_text(encoding="utf-8")
        for marker in REQUIRED_EXAMPLES:
            if marker not in examples:
                errors.append(f"Missing behavioral example marker: {marker}")

    guides_path = root / "references" / "clarification-guides.md"
    if guides_path.is_file():
        guides = guides_path.read_text(encoding="utf-8")
        for marker in REQUIRED_GUIDES:
            if marker not in guides:
                errors.append(f"Missing clarification guide marker: {marker}")

    return ValidationReport(errors=tuple(errors), warnings=tuple(warnings))
