import copy
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
import candidates  # noqa: E402
import validate  # noqa: E402
from common import load  # noqa: E402

NOW = datetime(2027, 1, 1, tzinfo=timezone.utc)
GOOD = {"sections": [{"id": "a", "title": "First Part", "about": "About it."}, {"id": "b", "title": "Second", "about": "More."}],
        "entries": [
            {"name": "Alpha", "url": "https://github.com/one/alpha", "section": "a", "description": "Opens a page and returns its text."},
            {"name": "beta", "url": "https://github.com/two/beta", "section": "a", "description": "Reads a file and counts its words."},
            {"name": "Aard", "url": "https://github.com/three/aard", "section": "b", "description": "Runs a model on your computer."}]}
FACTS = {"url": "https://github.com/one/alpha", "isArchived": False, "isFork": False, "stargazerCount": 5,
         "createdAt": "2026-01-01T00:00:00Z", "pushedAt": "2026-12-01T00:00:00Z", "licenseInfo": {"spdxId": "MIT"}}


class File(unittest.TestCase):
    def problems(self, index, **change):
        data = copy.deepcopy(GOOD)
        data["entries"][index].update(change)
        return " ".join(validate.check_file(data))

    def test_good_file_passes(self):
        self.assertEqual(validate.check_file(GOOD), [])

    def test_each_rule(self):
        for index, change, words in (
                (1, {"url": "https://github.com/One/Alpha"}, "same address as Alpha"),
                (1, {"name": "ALPHA"}, "same name as Alpha"),
                (0, {"url": "http://github.com/one/alpha"}, "the address must be"),
                (0, {"url": "https://github.com/one/alpha/tree/main"}, "the address must be"),
                (0, {"url": "https://github.com/one/alpha?ref=x"}, "the address must be"),
                (0, {"url": "https://github.com.evil.example/one/alpha"}, "the address must be"),
                (0, {"section": "zzz"}, "there is no section"),
                (0, {"description": "Short."}, "characters; it needs"),
                (0, {"description": "A" * 130 + "."}, "characters; it needs"),
                (0, {"description": "opens a page and returns it."}, "capital letter"),
                (0, {"description": "Opens a page and returns its text"}, "period"),
                (0, {"description": "The best tool to open a page."}, "is praise"),
                (0, {"description": "Opens a page, see https://x.example."}, "no links"),
                (0, {"name": "[Alpha](x)"}, "breaks the list"),
                (0, {"name": "Zeta"}, "Order:"),
                (0, {"stars": "5"}, "exactly these text fields"),
                (2, {"section": "a"}, "has no project")):
            with self.subTest(change=change):
                self.assertIn(words, self.problems(index, **change))

    def test_the_real_list_passes(self):
        self.assertEqual(validate.check_file(load()), [])

    def test_the_form_offers_every_section(self):
        form = (ROOT / ".github/ISSUE_TEMPLATE/1-propose.yml").read_text(encoding="utf-8")
        for section in load()["sections"]:
            self.assertIn(f"        - {section['title']}\n", form)


class Facts(unittest.TestCase):
    def problems(self, **change):
        return " ".join(validate.check_facts(GOOD["entries"][0], FACTS | change, NOW))

    def test_good_repository_passes(self):
        self.assertEqual(self.problems(), "")

    def test_each_rule(self):
        for change, words in (({"isArchived": True}, "archived"), ({"isFork": True}, "fork"),
                              ({"licenseInfo": None}, "open licence"), ({"licenseInfo": {"spdxId": "NOASSERTION"}}, "open licence"),
                              ({"createdAt": "2026-12-20T00:00:00Z"}, "less than 30 days"),
                              ({"pushedAt": "2026-05-01T00:00:00Z"}, "last 180 days"),
                              ({"url": "https://github.com/new/alpha"}, "moved to")):
            with self.subTest(change=change):
                self.assertIn(words, self.problems(**change))

    def test_missing_repository(self):
        self.assertIn("no public repository", validate.check_facts(GOOD["entries"][0], None, NOW)[0])


class Readme(unittest.TestCase):
    def test_render_and_place(self):
        text = build.render(GOOD)
        self.assertIn("- [First Part](#first-part)", text)
        self.assertIn("- [beta](https://github.com/two/beta) - Reads a file and counts its words.", text)
        page = build.place(f"top\n{build.START}\nold\n{build.END}\nend\n", text)
        self.assertTrue(page.startswith("top\n") and page.endswith("\nend\n"))
        self.assertNotIn("old", page)
        self.assertEqual(build.place(page, text), page)
        with self.assertRaises(SystemExit):
            build.place("no marks", text)


class Candidates(unittest.TestCase):
    def test_repository_of_a_record(self):
        self.assertEqual(candidates.repo_of({"url": "https://github.com/a/b/blob/HEAD/skills/x"}), "https://github.com/a/b")
        self.assertEqual(candidates.repo_of({"github_url": None, "url": "https://github.com/a/b.git"}), "https://github.com/a/b")
        self.assertIsNone(candidates.repo_of({"url": "https://example.com/a/b"}))

    def test_rule(self):
        self.assertFalse(candidates.passes(FACTS, NOW))
        self.assertTrue(candidates.passes(FACTS | {"stargazerCount": 1000}, NOW))
        self.assertFalse(candidates.passes(FACTS | {"stargazerCount": 1000, "pushedAt": "2026-09-01T00:00:00Z"}, NOW))


class Unreadable(unittest.TestCase):
    def test_a_project_we_could_not_read_is_a_note_and_a_missing_one_a_problem(self):
        entry = GOOD["entries"][0]
        self.assertEqual(validate.check_facts(entry, {"unread": 403}, NOW), [])
        self.assertEqual(len(validate.check_facts(entry, None, NOW)), 1)


if __name__ == "__main__":
    unittest.main()
