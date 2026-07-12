from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "AGENTS.md",
    "SYSTEM_PROMPT.md",
    "MEMORY_BANK.md",
    "DECISIONS.md",
    "TASKS.md",
    "LICENSE",
    "SECURITY.md",
    "docs/agent/AI_ONBOARDING.md",
    "docs/agent/PROJECT_CONTROL.md",
    "docs/agent/EVIDENCE_LOG.md",
    "docs/agent/RISK_LOG.md",
    "docs/agent/QA_BANK.md",
    "docs/partnership/COLLABORATION_BRIEF.md",
    "docs/partnership/RESPONSE_DRAFT.md",
    "docs/partnership/CONTENT_PLAN.md",
    "docs/partnership/SPONSORSHIP_DISCLOSURE.md",
    "docs/product/CONCEPT_SELECTION.md",
    "docs/product/CONCEPT_EXPLORATION_V2.md",
    "docs/product/REQUIREMENTS.md",
    "docs/product/TEST_PLAN.md",
    "docs/product/SAFETY.md",
    "docs/product/MANUFACTURING_CHECKLIST.md",
    "research_library/SOURCE_REGISTRY.md",
    "research_library/GAP_MAP.md",
    "research_library/evidence_matrices/EVMATRIX-20260712-001.md",
    "research_library/evidence_matrices/EVMATRIX-20260712-002.md",
    "research_library/search_logs/SEARCH-20260712-002.md",
    "hardware/README.md",
    "firmware/README.md",
    "ml/README.md",
    "dashboard/README.md",
    "mechanical/README.md",
    "data/README.md",
    "media/README.md",
    "results/README.md",
)

FORBIDDEN_LEGACY_TERMS = (
    "research_line_pending",
    "template_empty",
    "Educação Transdisciplinar",
    "Producao Cientifica em Educacao",
)


def read(relative_path: str, root: Path = ROOT) -> str:
    return (root / relative_path).read_text(encoding="utf-8")


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        path = root / relative_path
        if not path.is_file():
            errors.append(f"missing required file: {relative_path}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"empty required file: {relative_path}")

    markdown_files = list(root.rglob("*.md"))
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        for term in FORBIDDEN_LEGACY_TERMS:
            if term.casefold() in text.casefold():
                errors.append(f"legacy term '{term}' in {path.relative_to(root)}")

    if (root / "README.md").is_file():
        readme = read("README.md", root)
        if "Status: `concept_discovery_v2`" not in readme:
            errors.append("README must declare concept_discovery_v2")
        if "Nenhum conceito está selecionado" not in readme:
            errors.append("README must state that no concept is selected")
        if "não afirma conceito aprovado" not in readme.casefold():
            errors.append("README must explicitly avoid claiming an approved concept")
        if "não afirma patrocínio" not in readme.casefold():
            errors.append("README must explicitly avoid claiming sponsorship")

    if (root / "docs/partnership/RESPONSE_DRAFT.md").is_file():
        response = read("docs/partnership/RESPONSE_DRAFT.md", root)
        if "Status: `on_hold_concept_reopened`" not in response:
            errors.append("response draft must be on hold while concept selection is open")
        if "NÃO ENVIAR" not in response:
            errors.append("historical response draft must explicitly block sending")

    if (root / "docs/product/BOM_CANDIDATES.md").is_file():
        bom = read("docs/product/BOM_CANDIDATES.md", root)
        if re.search(r"\bC\d{4,}\b", bom):
            errors.append("BOM candidates must not contain unaudited LCSC codes")

    source_registry = root / "research_library/SOURCE_REGISTRY.md"
    sources_directory = root / "research_library/sources"
    if source_registry.is_file():
        registry = source_registry.read_text(encoding="utf-8")
        registered_source_ids = set(re.findall(r"SRC-\d{8}-\d{3}", registry))
        source_card_ids = {path.stem for path in sources_directory.glob("SRC-*.md")}
        for source_id in sorted(registered_source_ids - source_card_ids):
            errors.append(f"source card missing: research_library/sources/{source_id}.md")
        for source_id in sorted(source_card_ids - registered_source_ids):
            errors.append(f"source card missing from registry: {source_id}")

    concept_exploration = root / "docs/product/CONCEPT_EXPLORATION_V2.md"
    if concept_exploration.is_file():
        exploration = concept_exploration.read_text(encoding="utf-8")
        required_options = {
            "MakerCam Motion Rig",
            "Sketchbot Generative Drawing Robot",
            "Moti Expressive Desk Robot",
            "ServoLab Motion Bench",
            "Inspectron PCB Stage",
            "Kinetic Light Creature",
        }
        for option in sorted(required_options):
            if option not in exploration:
                errors.append(f"concept option missing from V2 exploration: {option}")
        if "Status: `user_ranking_pending`" not in exploration:
            errors.append("V2 exploration must await user ranking")

    requirements = root / "docs/product/REQUIREMENTS.md"
    tests = root / "docs/product/TEST_PLAN.md"
    if requirements.is_file() and tests.is_file():
        requirement_text = requirements.read_text(encoding="utf-8")
        test_text = tests.read_text(encoding="utf-8")
        referenced_tests = set(re.findall(r"TEST-[A-Z0-9-]+", requirement_text))
        planned_tests = set(re.findall(r"TEST-[A-Z0-9-]+", test_text))
        missing_tests = sorted(referenced_tests - planned_tests)
        for test_id in missing_tests:
            errors.append(f"requirement references undocumented test: {test_id}")

    result_files = [
        path
        for path in (root / "results").glob("RESULT-*.md")
        if path.is_file()
    ]
    if result_files:
        errors.append("proposal repository must not contain claimed RESULT files")

    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        print("Repository contract: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Repository contract: PASS ({len(REQUIRED_FILES)} required files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
