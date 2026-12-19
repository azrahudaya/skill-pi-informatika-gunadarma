"""Guard the corpus-grounded guidance added in skill version 1.1."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EmpiricalGuidanceTest(unittest.TestCase):
    def test_skill_links_all_new_guides(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for ref in (
            "references/empirical-corpus-profile.md",
            "references/writing-style-patterns.md",
            "references/uml-and-diagram-conventions.md",
            "references/agent-playbook.md",
        ):
            with self.subTest(ref=ref):
                self.assertIn(ref, skill)

    def test_corpus_profile_is_quantified_and_labeled(self) -> None:
        text = (ROOT / "references/empirical-corpus-profile.md").read_text(encoding="utf-8")
        for phrase in (
            "1.077", "148", "64", "567", "224", "Gambar 3. 1",
            "POLA", "WAJIB", "Use Case Diagram", "Activity Diagram",
            "70%", "31,8%",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_writing_patterns_cover_abstract_to_conclusion(self) -> None:
        text = (ROOT / "references/writing-style-patterns.md").read_text(encoding="utf-8")
        for phrase in (
            "Penelitian ini bertujuan", "200 kata", "1.1", "CRISP-DM",
            "black box", "UAT", "Bab IV", "Kata Kunci",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_uml_guide_has_generation_sources_and_audit(self) -> None:
        text = (ROOT / "references/uml-and-diagram-conventions.md").read_text(encoding="utf-8")
        for phrase in (
            "swimlane", "batas sistem", "<<include>>", "PlantUML", "Mermaid",
            "Use Case Diagram", "Activity Diagram", "Class Diagram",
            "Gambar 3.1", "Daftar periksa audit",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_agent_playbook_is_agent_agnostic(self) -> None:
        text = (ROOT / "references/agent-playbook.md").read_text(encoding="utf-8")
        for phrase in (
            "WAJIB", "SARAN", "POLA", "AMBIGU", "Claude Code",
            "Cursor", "Windsurf", "Prompt siap pakai",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
