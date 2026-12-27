import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update


def pull(id="a", state="MERGED", owner="someone", lines=3, title="Fix it", number=1):
    return {
        "id": id, "number": number, "title": title, "state": state,
        "createdAt": "2026-01-01T00:00:00Z", "mergedAt": "2026-01-02T00:00:00Z" if state == "MERGED" else None,
        "additions": lines, "deletions": 0,
        "repository": {"nameWithOwner": f"{owner}/tool", "owner": {"login": owner}},
    }


class Merge(unittest.TestCase):
    def test_sorts_pulls_by_state(self):
        record = update.merge({}, [pull(), pull("b", "OPEN"), pull("c", "CLOSED")])
        self.assertEqual([e["id"] for e in record["merged"]], ["a"])
        self.assertEqual([e["id"] for e in record["open"]], ["b"])

    def test_skips_own_repositories_and_empty_changes(self):
        record = update.merge({}, [pull(owner="justbeanie"), pull("b", lines=0)])
        self.assertEqual((record["merged"], record["open"]), ([], []))

    def test_keeps_a_merge_that_github_no_longer_returns(self):
        first = update.merge({}, [pull(), pull("b", "OPEN")])
        later = update.merge(first, [])
        self.assertEqual(later["merged"], first["merged"])
        self.assertEqual(later["open"], [])

    def test_follows_a_renamed_repository_without_a_second_entry(self):
        record = update.merge(update.merge({}, [pull()]), [pull(owner="moved")])
        self.assertEqual([e["repository"] for e in record["merged"]], ["moved/tool"])


class Stats(unittest.TestCase):
    def test_the_total_never_drops(self):
        self.assertEqual(update.merge(update.merge({}, [], 9), [], 4)["authored"], 9)

    def test_headline_numbers(self):
        record = update.merge({}, [pull(), pull("b"), pull("c", owner="other")], 1200)
        self.assertEqual([value for value, *_ in update.stats(record)], ["3", "2", "1,200", "1.5"])
        self.assertEqual(update.breakdown(record), [("someone/tool", 2), ("other/tool", 1)])

    def test_downloads_count_only_the_installed_file(self):
        releases = [{"assets": [{"name": "card.js", "download_count": n}, {"name": "SHA256SUMS", "download_count": 9}]} for n in (3, 4)]
        self.assertEqual(update.downloads(releases, "card.js"), 7)
        self.assertIsNone(update.downloads(releases, "other.zip"))

    def test_an_empty_record_still_has_pages(self):
        update.home(update.merge({}, []), {"featured": [], "marketplace": [], "projects": []})


class Pages(unittest.TestCase):
    def test_titles_cannot_break_the_table_or_add_html(self):
        text = update.plain("a | b <img src=x> [c](d) @someone")
        self.assertIn("\\|", text)
        self.assertNotIn("<img", text)
        self.assertNotIn("[c](d)", text)
        self.assertNotIn("@someone", text)
        page = update.home(update.merge({}, [pull(title="<script>x</script>")]), {"featured": [], "marketplace": [], "projects": []})
        self.assertNotIn("<script>", page["merged"])

    def test_place_replaces_only_its_own_part(self):
        page = "top\n<!-- x -->\nold\n<!-- /x -->\nend\n"
        once = update.place(page, {"x": "new"})
        self.assertEqual(once, "top\n<!-- x -->\nnew\n<!-- /x -->\nend\n")
        self.assertEqual(update.place(once, {"x": "new"}), once)

    def test_place_needs_its_marks(self):
        with self.assertRaises(ValueError):
            update.place("nothing here", {"x": "new"})


if __name__ == "__main__":
    unittest.main()
