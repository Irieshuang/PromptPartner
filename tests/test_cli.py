from __future__ import annotations

from .helpers import SkillTestCase
from prompt_partner.cli import main


class CliTests(SkillTestCase):
    def test_validate_command_succeeds(self) -> None:
        skill = self.copy_skill()
        exit_code = main(["validate", "--skill-dir", str(skill)])
        self.assertEqual(exit_code, 0)

    def test_build_command_creates_outputs(self) -> None:
        skill = self.copy_skill()
        output = self.temp_dir / "artifacts"
        exit_code = main(["build", "--skill-dir", str(skill), "--output-dir", str(output)])
        self.assertEqual(exit_code, 0)
        self.assertTrue((output / "prompt-partner.skill").is_file())
        self.assertTrue((output / "prompt-partner.zip").is_file())

    def test_validate_command_returns_one_for_invalid_skill(self) -> None:
        skill = self.copy_skill()
        (skill / "SKILL.md").write_text("not frontmatter\n", encoding="utf-8")
        exit_code = main(["validate", "--skill-dir", str(skill)])
        self.assertEqual(exit_code, 1)
