from __future__ import annotations

import unittest
from pathlib import Path

from scripts.validate_repository import REQUIRED_FILES, ROOT, validate_repository


class RepositoryContractTests(unittest.TestCase):
    def test_repository_contract_passes(self) -> None:
        self.assertEqual([], validate_repository(ROOT))

    def test_required_files_are_relative_and_unique(self) -> None:
        self.assertEqual(len(REQUIRED_FILES), len(set(REQUIRED_FILES)))
        for relative_path in REQUIRED_FILES:
            self.assertFalse(Path(relative_path).is_absolute())

    def test_partnership_is_not_claimed(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8").casefold()
        project_control = (
            ROOT / "docs/agent/PROJECT_CONTROL.md"
        ).read_text(encoding="utf-8").casefold()
        self.assertIn("não afirma patrocínio", readme)
        self.assertIn("partner-confirmed", project_control)
        self.assertIn("bloqueado", project_control)

    def test_results_are_empty_by_design(self) -> None:
        result_files = list((ROOT / "results").glob("RESULT-*.md"))
        self.assertEqual([], result_files)


if __name__ == "__main__":
    unittest.main()
