from __future__ import annotations

from .helpers import SkillTestCase
from prompt_partner.skill import load_skill
from prompt_partner.validation import validate_skill


class SkillValidationTests(SkillTestCase):
    def test_repository_skill_is_valid(self) -> None:
        report = validate_skill(self.copy_skill())
        self.assertEqual(report.errors, ())
        self.assertTrue(report.ok)

    def test_frontmatter_contains_canonical_name(self) -> None:
        document = load_skill(self.copy_skill())
        self.assertEqual(document.name, "prompt-partner")
        self.assertEqual(set(document.metadata), {"name", "description"})

    def test_rejects_extra_frontmatter_key(self) -> None:
        skill = self.copy_skill()
        skill_file = skill / "SKILL.md"
        text = skill_file.read_text(encoding="utf-8")
        skill_file.write_text(text.replace("---\n", "---\nversion: 0.1.0\n", 1), encoding="utf-8")
        report = validate_skill(skill)
        self.assertFalse(report.ok)
        self.assertTrue(any("exactly the keys" in error for error in report.errors))

    def test_rejects_missing_reference(self) -> None:
        skill = self.copy_skill()
        (skill / "references" / "examples.md").unlink()
        report = validate_skill(skill)
        self.assertFalse(report.ok)
        self.assertTrue(any("references/examples.md" in error for error in report.errors))

    def test_rejects_missing_behavioral_rule(self) -> None:
        skill = self.copy_skill()
        skill_file = skill / "SKILL.md"
        text = skill_file.read_text(encoding="utf-8")
        skill_file.write_text(text.replace("默认以一句与任务匹配的身份开场", "身份规则已删除"), encoding="utf-8")
        report = validate_skill(skill)
        self.assertFalse(report.ok)
        self.assertTrue(any("behavioral rule" in error for error in report.errors))

    def test_rejects_name_directory_mismatch(self) -> None:
        skill = self.copy_skill()
        skill_file = skill / "SKILL.md"
        text = skill_file.read_text(encoding="utf-8").replace("name: prompt-partner", "name: other-name", 1)
        skill_file.write_text(text, encoding="utf-8")
        report = validate_skill(skill)
        self.assertFalse(report.ok)
        self.assertTrue(any("must match directory" in error for error in report.errors))
