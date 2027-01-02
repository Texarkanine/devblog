"""LLM indexes and sidecars built from the site's llm_sidecars config and scope builders."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PLUGINS = ("20_llms_scope_builders.rb", "garden_archives.rb", "navigational_tags.rb")

CONFIG = """\
title: Fixture
url: http://example.test
permalink: /:title:output_ext
collections:
  garden:
    output: true
    permalink: /garden/:path:output_ext
jekyll-archives:
  enabled: [tags, categories]
  layouts:
    tag: archive
    category: archive
  permalinks:
    tag: /tags/:name/
    category: /categories/:name/
  collections:
    garden:
      enabled: [tags]
      layouts:
        tag: archive
      permalinks:
        tag: /garden/tags/:name/
"""

DOCUMENTS = {
    "_posts/2026-01-01-alpha.md": ("Alpha", "author: ada\ntags: [shared, solo]\ncategories: [essay]\n"),
    "_posts/2026-01-02-beta.md": ("Beta", "author: bob\ntags: [shared]\n"),
    "_posts/2026-01-03-gamma.md": ("Gamma", ""),
    "_garden/fern.md": ("Fern", "tags: [green]\n"),
    "_garden/moss.md": ("Moss", "tags: [green]\n"),
    "_garden/rose.md": ("Rose", ""),
    "about.md": ("About", ""),
    "missing.md": ("Missing", "permalink: /error/404.html\n"),
}


def _site_sidecars_config():
    """Return the top-level llm_sidecars block of the real site config."""
    text = (REPO / "_config.yaml").read_text(encoding="utf-8")
    match = re.search(r"^llm_sidecars:\n(?:(?:[ \t]+.*)?\n?)*", text, re.MULTILINE)
    if match is None:
        raise AssertionError("no llm_sidecars block in _config.yaml")
    return match.group(0)


class LlmsScopesTests(unittest.TestCase):
    """One throwaway site built with the real llm_sidecars config and scope plugins."""

    @classmethod
    def setUpClass(cls):
        work = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, work, ignore_errors=True)
        source = work / "src"
        cls.dest = work / "dest"

        files = {
            "_config.yaml": CONFIG + _site_sidecars_config(),
            "_data/authors.yaml": "ada:\n  name: Ada Lovelace\n",
            "_layouts/archive.html": "{{ content }}",
        }
        for name, (title, front_matter) in DOCUMENTS.items():
            files[name] = f"---\ntitle: {title}\n{front_matter}---\nBody of {title}.\n"
        for name, content in files.items():
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        (source / "_plugins").mkdir()
        for plugin in PLUGINS:
            shutil.copy(REPO / "_plugins" / plugin, source / "_plugins" / plugin)

        env = os.environ.copy()
        env["BUNDLE_GEMFILE"] = str(REPO / "Gemfile")
        env["JEKYLL_NO_BUNDLER_REQUIRE"] = "1"
        result = subprocess.run(
            ["bundle", "exec", "jekyll", "build", "--source", str(source), "--destination", str(cls.dest)],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            raise AssertionError(result.stdout + "\n" + result.stderr)

    def test_root_index_lists_posts_pages_and_garden(self):
        """Posts, standalone pages, and garden pages all appear in /llms.txt."""
        self.assertEqual(
            {"/alpha.md", "/beta.md", "/gamma.md", "/about.md", "/garden/fern.md", "/garden/moss.md", "/garden/rose.md"},
            self._links("llms.txt"),
        )

    def test_excluded_page_stays_out(self):
        """A page under /error/ gets no index entry and no sidecar."""
        self.assertTrue((self.dest / "error/404.html").is_file())
        self.assertNotIn("/error/404.md", self._links("llms.txt"))
        self.assertFalse((self.dest / "error/404.md").exists())

    def test_full_text_and_builtin_scopes_are_written(self):
        """llms-full.txt and the category and garden collection scopes are on."""
        self.assertIn("Body of Alpha.", self._read("llms-full.txt"))
        self.assertEqual({"/alpha.md"}, self._links("categories/essay/llms.txt"))
        self.assertEqual(
            {"/garden/fern.md", "/garden/moss.md", "/garden/rose.md"},
            self._links("garden/llms.txt"),
        )

    def test_post_tag_scope_lists_only_its_posts(self):
        """A tag shared by two posts gets an index of just those posts."""
        self.assertEqual({"/alpha.md", "/beta.md"}, self._links("tags/shared/llms.txt"))

    def test_singleton_tag_gets_no_scope(self):
        """A tag on one post has no archive page, so it gets no index."""
        self.assertFalse((self.dest / "tags/solo/llms.txt").exists())

    def test_garden_tag_scope_lists_only_its_pages(self):
        """A tag shared by two garden pages gets an index of just those pages."""
        self.assertEqual({"/garden/fern.md", "/garden/moss.md"}, self._links("garden/tags/green/llms.txt"))

    def test_author_scope_lists_only_that_authors_posts(self):
        """An author's index uses the display name and lists only their posts."""
        self.assertIn("> Author: Ada Lovelace", self._read("authors/ada/llms.txt"))
        self.assertEqual({"/alpha.md"}, self._links("authors/ada/llms.txt"))
        self.assertEqual({"/beta.md"}, self._links("authors/bob/llms.txt"))

    def _read(self, relative):
        path = self.dest / relative
        self.assertTrue(path.is_file(), f"missing {relative}")
        return path.read_text(encoding="utf-8")

    def _links(self, relative):
        return set(re.findall(r"\]\(http://example\.test([^)]+)\)", self._read(relative)))
