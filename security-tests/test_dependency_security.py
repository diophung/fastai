"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def locked_gems(path, name):
    text = (ROOT / path).read_text(encoding="utf-8")
    return re.findall(rf"^    {re.escape(name)} \(([^)]+)\)$", text, re.MULTILINE)


class DependencySecurity(unittest.TestCase):
    def test_addressable(self):
        values = locked_gems("docs/Gemfile.lock", "addressable")
        self.assertTrue(values, "Missing addressable")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.1"))

    def test_tzinfo(self):
        values = locked_gems("docs/Gemfile.lock", "tzinfo")
        self.assertTrue(values, "Missing tzinfo")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.2.10"))

    def test_nokogiri(self):
        values = locked_gems("docs/Gemfile.lock", "nokogiri")
        self.assertTrue(values, "Missing nokogiri")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.13.6"))

    def test_rubyzip(self):
        values = locked_gems("docs/Gemfile.lock", "rubyzip")
        self.assertTrue(values, "Missing rubyzip")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.3.0"))


if __name__ == "__main__":
    unittest.main()
