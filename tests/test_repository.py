from __future__ import annotations

import re
import tomllib

from .helpers import ROOT, SkillTestCase
from prompt_partner import __version__


class RepositoryContractTests(SkillTestCase):
    def test_release_and_community_files_exist(self) -> None:
        required = (
            "README.md",
            "LICENSE",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            ".github/workflows/ci.yml",
            "docs/architecture.md",
            "docs/installation.md",
            "docs/quality.md",
            "assets/banner.png",
            "assets/workflow.png",
            "dist/prompt-partner.skill",
            "dist/prompt-partner.zip",
        )
        for relative in required:
            self.assertTrue((ROOT / relative).is_file(), f"Missing repository file: {relative}")

    def test_readme_local_markdown_links_resolve(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", readme)
        for link in links:
            target = link.strip().split("#", 1)[0]
            if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
                continue
            self.assertTrue((ROOT / target).exists(), f"Broken README link: {link}")

    def test_versions_are_consistent(self) -> None:
        with (ROOT / "pyproject.toml").open("rb") as file:
            project = tomllib.load(file)
        self.assertEqual(project["project"]["version"], __version__)
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"[{__version__}]", changelog)

    def test_readme_contains_real_repository_and_no_placeholders(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Install PromptPartner (prompt-partner) from https://github.com/Irieshuang/PromptPartner", readme)
        self.assertNotIn("YOUR-" + "USERNAME", readme)
        self.assertTrue((ROOT / "prompt-partner" / "SKILL.md").is_file())
