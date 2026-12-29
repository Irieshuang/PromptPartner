from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

SKILL_DIR = ROOT / "prompt-partner"
TEST_TEMP_ROOT = ROOT / "tests" / ".tmp"


class SkillTestCase(unittest.TestCase):
    def setUp(self) -> None:
        TEST_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
        self._temporary_directory = tempfile.TemporaryDirectory(dir=TEST_TEMP_ROOT)
        self.temp_dir = Path(self._temporary_directory.name)
        self.addCleanup(self._temporary_directory.cleanup)

    def copy_skill(self) -> Path:
        destination = self.temp_dir / SKILL_DIR.name
        shutil.copytree(SKILL_DIR, destination)
        return destination
