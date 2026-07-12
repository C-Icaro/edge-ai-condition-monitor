from __future__ import annotations

import shutil
import tempfile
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

    def test_standalone_validator_requires_sponsorship_disclaimer(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary_root = Path(temporary_directory) / "repository"
            shutil.copytree(
                ROOT,
                temporary_root,
                ignore=shutil.ignore_patterns(".git", "__pycache__"),
            )
            readme_path = temporary_root / "README.md"
            readme = readme_path.read_text(encoding="utf-8").replace(
                "Este repositório não afirma patrocínio.",
                "Aviso de patrocínio removido.",
            )
            readme_path.write_text(readme, encoding="utf-8")

            errors = validate_repository(temporary_root)

            self.assertIn(
                "README must explicitly avoid claiming sponsorship",
                errors,
            )

    def test_concept_selection_is_reopened(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        response = (
            ROOT / "docs/partnership/RESPONSE_DRAFT.md"
        ).read_text(encoding="utf-8")
        exploration = (
            ROOT / "docs/product/CONCEPT_EXPLORATION_V2.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Status: `concept_discovery_v2`", readme)
        self.assertIn("Nenhum conceito está selecionado", readme)
        self.assertIn("Status: `on_hold_concept_reopened`", response)
        self.assertIn("NÃO ENVIAR", response)
        self.assertIn("Status: `user_ranking_pending`", exploration)

    def test_results_are_empty_by_design(self) -> None:
        result_files = list((ROOT / "results").glob("RESULT-*.md"))
        self.assertEqual([], result_files)


if __name__ == "__main__":
    unittest.main()
