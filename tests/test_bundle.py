from __future__ import annotations

import zipfile

from .helpers import SkillTestCase
from prompt_partner.bundle import build_archives


class BundleTests(SkillTestCase):
    def test_build_creates_identical_verified_archives(self) -> None:
        skill = self.copy_skill()
        result = build_archives(skill, self.temp_dir / "dist")
        skill_archive, zip_archive = result.archives

        self.assertTrue(skill_archive.is_file())
        self.assertTrue(zip_archive.is_file())
        self.assertEqual(skill_archive.read_bytes(), zip_archive.read_bytes())
        self.assertEqual(len(set(result.checksums.values())), 1)

        with zipfile.ZipFile(skill_archive) as archive:
            self.assertIsNone(archive.testzip())
            self.assertIn("prompt-partner/SKILL.md", archive.namelist())
            self.assertTrue(all(name.startswith("prompt-partner/") for name in archive.namelist()))

    def test_build_is_reproducible(self) -> None:
        skill = self.copy_skill()
        output = self.temp_dir / "dist"
        first = build_archives(skill, output)
        first_bytes = first.archives[0].read_bytes()
        second = build_archives(skill, output)
        self.assertEqual(first_bytes, second.archives[0].read_bytes())
        self.assertEqual(first.checksums, second.checksums)

    def test_invalid_skill_is_not_packaged(self) -> None:
        skill = self.copy_skill()
        (skill / "references" / "clarification-guides.md").unlink()
        with self.assertRaises(ValueError):
            build_archives(skill, self.temp_dir / "dist")
        self.assertFalse((self.temp_dir / "dist" / "prompt-partner.skill").exists())
