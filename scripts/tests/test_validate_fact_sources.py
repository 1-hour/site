import importlib.util
import pathlib
import tempfile
import unittest
from unittest import mock

import yaml

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "validate-fact-sources.py"
SPEC = importlib.util.spec_from_file_location("validate_fact_sources", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def evidence():
    return {
        "reviewer": "patrol",
        "reviewed_at": "2026-12-22",
        "coverage_complete": True,
        "basis": {
            "type": "real_case",
            "note": "Original post documents the complete workflow.",
            "evidence": "https://example.com/original-case",
        },
        "claims": [
            {
                "id": "cli-version",
                "type": "version",
                "claim": "The tutorial names the tested CLI version.",
                "anchors": {"en": "Install version 2.1", "zh": "安装 2.1 版本"},
                "sources": [{"url": "https://example.com/docs", "accessed_at": "2026-12-22"}],
                "review_after": "2027-01-22",
            }
        ],
    }


class FactSourceValidationTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        self.content = self.root / "content"
        self.tutorial = self.content / "tutorials" / "example-tutorial"
        self.tutorial.mkdir(parents=True)
        (self.tutorial / "en.mdx").write_text("---\ntitle: Example\n---\nInstall version 2.1 now.\n", encoding="utf-8")
        (self.tutorial / "zh.mdx").write_text("---\ntitle: 示例\n---\n现在安装 2.1 版本。\n", encoding="utf-8")
        (self.tutorial / "meta.yaml").write_text("slug: example-tutorial\n", encoding="utf-8")
        self.topics = self.root / "topics.yaml"
        self.topics.write_text(yaml.safe_dump({"queue": [{"slug": "example-tutorial", "fact_check": evidence()}]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_merge_and_validate_complete_evidence(self):
        self.assertEqual(validator.validate_topic(self.topics, "example-tutorial"), [])
        self.assertEqual(validator.merge_topic_evidence(self.topics, self.content, "example-tutorial"), [])
        self.assertEqual(validator.validate_tutorial(self.topics, self.content, "example-tutorial"), [])

    def test_missing_sources_block_generation(self):
        item = yaml.safe_load(self.topics.read_text(encoding="utf-8"))["queue"][0]
        item["fact_check"]["claims"][0]["sources"] = []
        self.topics.write_text(yaml.safe_dump({"queue": [item]}), encoding="utf-8")
        errors = validator.validate_topic(self.topics, "example-tutorial")
        self.assertTrue(any("at least one source" in error for error in errors))

    def test_wrong_anchor_blocks_publish(self):
        item = yaml.safe_load(self.topics.read_text(encoding="utf-8"))["queue"][0]
        item["fact_check"]["claims"][0]["anchors"]["zh"] = "正文不存在的话"
        self.topics.write_text(yaml.safe_dump({"queue": [item]}), encoding="utf-8")
        self.assertEqual(validator.merge_topic_evidence(self.topics, self.content, "example-tutorial"), [])
        errors = validator.validate_tutorial(self.topics, self.content, "example-tutorial")
        self.assertTrue(any("exact text not found" in error for error in errors))

    def test_chinese_version_requires_real_world_basis(self):
        item = yaml.safe_load(self.topics.read_text(encoding="utf-8"))["queue"][0]
        del item["fact_check"]["basis"]
        self.topics.write_text(yaml.safe_dump({"queue": [item]}), encoding="utf-8")
        errors = validator.validate_topic(self.topics, "example-tutorial")
        self.assertTrue(any("basis is required" in error for error in errors))

    def test_new_tutorial_detection_includes_untracked_directories(self):
        completed = mock.Mock(stdout="?? tutorials/untracked/\nA  tutorials/staged/meta.yaml\n M tutorials/existing/meta.yaml\n")
        with mock.patch.object(validator.subprocess, "run", return_value=completed):
            self.assertEqual(validator.new_tutorial_slugs(self.content), ["staged", "untracked"])


if __name__ == "__main__":
    unittest.main()
