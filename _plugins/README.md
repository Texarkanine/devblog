# Custom Jekyll Plugins

## image_paths.rb

Automatically resolves relative image paths based on each document's source directory and applies CDN configuration.

### Features

- **Automatic Path Resolution**: Relative image paths are automatically resolved from the document's collection path (e.g., `blog/record/_posts/...` -> `/blog/record/<image>`)
- **CDN Integration**: Applies the `image_paths.base_url` configuration (or `ASSET_HOST` environment variable) to all image paths
- **Smart URL Handling**: Preserves external URLs and protocol-relative URLs unchanged

### Usage

Simply write standard Markdown in your posts:

```markdown
![Alt text](image.jpg)
```

The plugin will automatically transform this based on your post's location and CDN configuration.

### Example

**Post location:** `blog/record/_posts/2025-11-25-look-at-this-dog.md`

**Configuration:**
```yaml
image_paths:
  base_url: /assets/img
```

**Markdown:**
```markdown
![Look at this dog](thisdog.jpg)
```

**Result:**
```html
<img src="/assets/img/blog/record/thisdog.jpg" alt="Look at this dog">
```

### Image Path Handling

| Input Type        | Example                          | Output                                   |
|-------------------|----------------------------------|------------------------------------------|
| Relative path     | `image.jpg`                      | `/assets/img/blog/record/image.jpg`      |
| Absolute path     | `/blog/record/image.jpg`         | `/assets/img/blog/record/image.jpg`      |
| External URL      | `https://example.com/img.jpg`    | `https://example.com/img.jpg` (unchanged)|
| Protocol-relative | `//cdn.example.com/img.jpg`      | `//cdn.example.com/img.jpg` (unchanged)  |

### Configuration

Configure the CDN base URL in `_config.yaml`:

```yaml
image_paths:
  base_url: /assets/img  # For local development
  # base_url: https://cdn.example.com  # For production with real CDN
```

Or use the `ASSET_HOST` environment variable (takes priority over config):

```bash
ASSET_HOST=https://cdn.example.com bundle exec jekyll build
```

---

## 05_heading_anchor_links.rb

Adds a configurable anchor link to each heading (h1–h6) that has an `id`, so readers can copy or open fragment URLs. The link is visible on hover (CSS); no client-side JS.

### Configuration

In `_config.yaml`:

```yaml
heading_anchor:
  icon: "#"              # default; use "#", "¶", "§", or any character(s)
  exclude_index: true    # default true; when true, no anchors on the site index page
```

### Behavior

- Runs at build time (post_render hook).
- Only headings that already have an `id` (Kramdown adds these by default) get the link.
- When `heading_anchor.exclude_index` is true (default), the site index page is skipped (no heading anchors on the main page).
- The link has class `heading-anchor` and `aria-label="Link to this section"` for accessibility.

---

## image_sizing.rb

### Features

- **Extended Syntax**: Support for dimension specification using `=WIDTHxHEIGHT` syntax
- **Flexible Sizing**: Width-only, height-only, both, or neither
- **Transparent**: Works seamlessly with standard Markdown when no sizing specified

### Usage

Add dimension specifications after the image URL:

```markdown
![Alt text](image.jpg =300x200)
```

### Syntax Options

|      Syntax       |       Description         |            Example             |
|:------------------|:--------------------------|:-------------------------------|
| `=WIDTHxHEIGHT`   | Set both width and height | `![Dog](dog.jpg =300x200)`     |
| `=WIDTHx`         | Set width only            | `![Dog](dog.jpg =400x)`        |
| `=xHEIGHT`        | Set height only           | `![Dog](dog.jpg =x300)`        |
| `=WIDTH`          | Set width (shorthand)     | `![Dog](dog.jpg =250)`         |

### Examples

**Width and height:**
```markdown
![Portrait](photo.jpg =300x400)
```

Result:
```html
<p><a href="..." target="_blank" rel="noopener"><img src="..." alt="Portrait" width="300" height="400"></a></p>
```

**Width only:**
```markdown
![Landscape](photo.jpg =600x)
```

Result:
```html
<p><a href="..." target="_blank" rel="noopener"><img src="..." alt="Landscape" width="600"></a></p>
```

**Height only:**
```markdown
![Tall image](photo.jpg =x500)
```

Result:
```html
<p><a href="..." target="_blank" rel="noopener"><img src="..." alt="Tall image" height="500"></a></p>
```

### Auto-Linking

**Any** sized image (with width, height, or both) is automatically wrapped in an anchor tag linking to the full-resolution image. The links open in a new tab (`target="_blank"`) with `rel="noopener"` for security.

**Exception:** If an image is already inside a link (e.g., `[text ![img](url =300x) more](link)`), no additional anchor is added.

**Note:** Unsized images (standard Markdown with no `=` syntax) are NOT auto-linked.

### Integration

This plugin works independently of `image_paths.rb` - both process images in sequence, so you can use sizing syntax with relative paths:

```markdown
![Dog](thisdog.jpg =x400)
```

The image_sizing plugin processes first (parsing the syntax), then image_paths resolves the path and applies CDN configuration.

Under the hood, `image_sizing.rb` registers a `:pre_render` hook to insert sizing markers before Markdown becomes HTML, and both plugins register `:post_render` hooks to rewrite the final `<img>` tags for dimensions and CDN-aware paths.

---

## href_decorator.rb

Automatically decorates internal links matching configurable patterns with configurable HTML attributes (e.g., `target="_blank"`, `rel="noopener"`, etc.).

### Features

- **Pattern-Based Matching**: Uses configurable regex patterns to identify which links should be decorated
- **Configurable Properties**: Fully configurable HTML attributes to add (not limited to `target` and `rel`)
- **Per-Pattern Overrides**: Each pattern can override or remove global properties
- **All Links**: Processes all links (both internal and external) that match configured patterns
- **Smart Attribute Handling**: Only adds attributes that aren't already present, avoiding duplicates

### Usage

Simply write standard Markdown links:

```markdown
[PDF document](/assets/pdf/file.pdf)
[Another PDF](./documents/report.pdf)
```

The plugin will automatically add configured properties to links matching your configured patterns.

### Configuration

Configure global properties and per-pattern overrides in `_config.yaml`:

```yaml
href_decorator:
  properties:
    - target: _blank
  patterns:
    - '/assets/':
        properties:
          - rel: noopener
    - '.*\.pdf$':
        properties:
          - rel: noopener
    - 'special-pattern':
        properties:
          - rel: noopener
          - target: false  # Disables inheritance of global target property
    - '.*\.pdf$':
        properties:
          - download: true  # Boolean attribute (no value): <a download>
```

**Global Properties** (`properties`): Array of hashes defining default attributes to add to all matching links.

**Patterns** (`patterns`): Array of pattern objects, where each object has:
- A key that is the regex pattern (quoted string)
- A `properties` array that can override or remove global properties

**Pattern Property Overrides**:
- Properties in a pattern's `properties` array override global properties
- Setting a property to `false` disables inheritance (removes the property even if set globally)
- Setting a property to `true` creates a boolean attribute with no value (e.g., `download` becomes `<a download>`)
- **Multiple patterns can match**: If a link matches multiple patterns, all matching patterns' properties are merged
- **Later patterns win**: When multiple patterns match, properties are merged in order with later patterns overriding earlier ones
- This allows you to combine general patterns (e.g., `/assets/`) with specific patterns (e.g., `.+\.pdf$`) without worrying about order

**Patterns** are regular expressions, so you can match:
- Specific paths: `'/assets/pdf/'`
- File extensions: `'.*\.pdf$'`, `'.*\.(pdf|zip|doc)$'`
- Relative paths: `'\./.*assets.*'`
- External URLs: `'https?://'`
- Any combination of the above

**Properties** are HTML attributes to add. Common examples:
- `target: _blank` - Opens link in new tab
- `rel: noopener` - Security attribute for `target="_blank"`
- `download: true` - Boolean attribute that forces download (renders as `<a download>`)
- `target: false` - Disables inheritance of global `target` property (when used in pattern properties)
- Any other valid HTML attribute

### Examples

**Configuration:**
```yaml
href_decorator:
  properties:
    - target: _blank
  patterns:
    - '/assets/':
        properties:
          - rel: noopener
    - '.*\.pdf$':
        properties:
          - download: true  # Boolean attribute: <a download>
    - 'special-case':
        properties:
          - rel: noopener
          - target: false  # This pattern won't have target="_blank"
```

**Markdown:**
```markdown
[PDF](/assets/pdf/foo.pdf)
[Another PDF](./documents/report.pdf)
[Special link](special-case)
[Regular page](/about)
```

**Result:**
```html
<a href="/assets/pdf/foo.pdf" target="_blank" rel="noopener" download>PDF</a>
<a href="./documents/report.pdf" target="_blank" rel="noopener" download>Another PDF</a>
<a href="special-case" rel="noopener">Special link</a>
<a href="/about">Regular page</a>
```

**Note:** The PDF link `/assets/pdf/foo.pdf` matches both `/assets/` and `.*\.pdf$` patterns. It gets:
- `target: _blank` from global properties
- `rel: noopener` from the `/assets/` pattern
- `download: true` from the `.*\.pdf$` pattern

All matching patterns are merged, with later patterns overriding earlier ones when there are conflicts.

### Integration

This plugin runs after `image_paths.rb` in the `:post_render` hook, so it processes the final HTML output. It can be used to build `jekyll-target-blank`-like functionality by configuring patterns that match external URLs (e.g., `'https?://'`).

---

## garden_archives.rb

Generates tag/category archive pages for custom collections (e.g., `garden`) by reusing `jekyll-archives`.

### Features

- **Collection-aware archives**: Applies `jekyll-archives` logic to any collection listed under `jekyll-archives.collections`.
- **Layout/permalink inheritance**: Falls back to the global `jekyll-archives` layouts/permalinks if a collection-specific value isn’t provided.
- **Automatic page injection**: Emits `Jekyll::Archives::Archive` pages so the output matches built-in tag archives.
- **Singleton tag omission**: When `type` is `tags`, archive pages are only emitted for tags that appear on ≥ `NavigationalTags::MIN_DOCS` documents (see `navigational_tags.rb`). Category archives are not filtered.

### Configuration

Add a collection block under `jekyll-archives` in `_config.yaml`:

```yaml
jekyll-archives:
  enabled:
    - tags
  layouts:
    tag: tag-archive
  permalinks:
    tag: '/tags/:name/'
  collections:
    garden:
      enabled:
        - tags
      layouts:
        tag: garden-tag-archive
      permalinks:
        tag: '/garden/tags/:name/'
```

Running `bundle exec jekyll build` then produces `/garden/tags/<slug>/` pages that list garden notes sharing that tag (tags with only one note are skipped).

---

## garden_in_feed.rb

The posts Atom feed at `/feed.xml` also lists garden pages. `jekyll-feed` still writes that file and still sorts by document date, so a garden page shows up when its planted date is among the newest entries. A feed for the garden collection, if one is configured, stays garden pages only.

---

## lexical_list_tabs.rb

One leading tab on a continuation line of a list item is one list level. Indent a list item's paragraphs, sub-lists, and code fences with a tab, and any further tabs reach the content unchanged:

````markdown
- **"I build two images."** Then your build graph has two nodes.

	```makefile
	build-docker-foo:
		$(MAKE) build-docker IMAGE=my-foo-image
	```
````

The code block renders flush left, and the recipe line keeps its tab.

### Why

kramdown measures list indentation in columns and counts a tab as four ([syntax: lists](https://kramdown.gettalong.org/syntax.html#lists)). Under `- ` the item's text starts at column 2, so stock kramdown keeps the tab's two spare columns as spaces in front of every code line. It also rewrites every later leading tab as four spaces ([`list.rb` line 88](https://github.com/gettalong/kramdown/blob/REL_2_5_2/lib/kramdown/parser/kramdown/list.rb#L88)). The maintainer [declined](https://github.com/gettalong/kramdown/issues/778#issuecomment-1427149252) to change the column rule.

### Behavior

- Applies to ordered lists, unordered lists, and definition lists, at every nesting depth. Each level removes one tab.
- A line that begins with spaces is handled by kramdown as before, so space-indented list content renders as it always did.
- A marker whose text starts past column 4 (`100. item`) also takes one tab per level. Stock kramdown wants two there.
- Mixing tab-indented and space-indented sub-list items under one parent can change which list they join. Use one style per list.

### How

kramdown has no hook at the line that expands tabs, so the plugin prepends two small modules:

- On `Kramdown::Parser::Kramdown#parse_first_list_line`, it replaces the regexp that matches continuation lines with one that carries the item's indentation.
- On `Kramdown::Utils::StringScanner#scan`, it swaps the first tab of a line matched by that regexp for the item's indentation in spaces. kramdown then strips those spaces and leaves the rest of the line alone. A blank line has no non-whitespace character, so it misses that regexp and kramdown scans it with the blank-line pattern. The same `scan` removes one leading tab from each line of that match and leaves it a blank line.

The plugin raises at build time if a kramdown upgrade changes what `parse_first_list_line` returns. `tests/test_lexical_list_tabs.py` covers the rendering.

Jekyll caches converted Markdown by content. After changing this plugin, delete `.jekyll-cache/` before the next build, or unchanged pages keep their old HTML.

---

## navigational_tags.rb

Defines the shared threshold for **navigational** tags and suppresses singleton **post** tag archives from stock `jekyll-archives`.

### Behavior

- `NavigationalTags::MIN_DOCS` (currently `2`) and `NavigationalTags.keep?(docs)` — a tag is navigational when it appears on at least that many documents in its collection.
- Monkey-patches `Jekyll::Archives::Archives#tags` so `read_tags` only builds archive pages for navigational post tags. Does **not** mutate `site.tags` (Liquid still needs full counts for plain-text vs link decisions on layouts and index pages).
- Garden tag archives and jekyll-llm-sidecars tag scopes use the same helper (see `garden_archives.rb` and `20_llms_scope_builders.rb`). Content layouts and `/tags/` / `/garden/tags/` indexes apply the same threshold in Liquid.

---

## link_card_tag.rb

Liquid tag that renders a centered blockquote “card” and optionally archives each URL via archive.org’s SavePageNow API.

### Usage

```liquid
{% linkcard https://example.com "Optional Title" %}
{% linkcard https://example.com archive:https://web.archive.org/web/20250101000000/https://example.com %}
{% linkcard https://example.com archive:none %}
```

- First argument: URL (required; can be literal or Liquid expression).
- Remaining text: optional title; omitted if blank.
- `archive:` option: optional archive URL, or `none` (case-insensitive) to opt out of archiving entirely.

### Features

- **Explicit archive URLs**: Use `archive:<url>` to provide a specific archive URL for a linkcard. This bypasses all lookup and submission logic.
- **Opt-out of archiving**: Use `archive:none` to completely disable archiving for a specific linkcard, even when archiving is globally enabled. This skips both lookup and submission.
- **SavePageNow integration**: When `JEKYLL_HIGHLIGHT_CARDS_ARCHIVE_SAVE=1` is set, each card submits its URL to `https://web.archive.org/save/...` and renders an `(archive)` badge if the response returns a `Content-Location`.
- **Existing snapshot fallback**: When `LINKCARD_ARCHIVE=1` (or `JEKYLL_HIGHLIGHT_CARDS_ARCHIVE_SAVE=1`), the tag queries the Wayback CDX API for the latest available snapshot and links to that even if no fresh submission runs.
- **Per-build caching**: Each unique URL is archived/looked-up at most once per build even if referenced multiple times.
- **Logging**: Emits `linkcard Submitting to SavePageNow: <url>` and success/failure logs via `Jekyll.logger`.
- **Styling hooks**: Renders predictable HTML so you can target `.link-card` or override inline styles.

### Environment Variables

- `LINKCARD_ARCHIVE` - set to `1` to render archive links (uses existing snapshots only).
- `JEKYLL_HIGHLIGHT_CARDS_ARCHIVE_SAVE` - set to `1` to submit new snapshots and implies `LINKCARD_ARCHIVE`.
- `JEKYLL_HIGHLIGHT_CARDS_UA` - custom User-Agent string for archive requests.
- `LINKCARD_ARCHIVE_CONTACT` - inserted into the default UA when `JEKYLL_HIGHLIGHT_CARDS_UA` isn’t provided; typically an email or profile URL.

Example GitHub Actions step:

```yaml
- name: Build site
  run: bundle exec jekyll build
  env:
    JEKYLL_HIGHLIGHT_CARDS_ARCHIVE_SAVE: "1"
    JEKYLL_HIGHLIGHT_CARDS_UA: "my-archiver/1.0 (+https://example.com/about)"
    LINKCARD_ARCHIVE_CONTACT: "ops@example.com"
```

If SavePageNow doesn’t return a snapshot URL (e.g., queued or rate-limited), the card still renders normally but the `(archive)` line is omitted - no build failure occurs.

---

## 20_llms_scope_builders.rb

Registers [`jekyll-llm-sidecars`](https://github.com/Texarkanine/jekyll-llm-sidecars) scope builders so LLM indexes land beside author and tag archives:

| Scope | Path | Source |
|-------|------|--------|
| Post tags | `/tags/:name/llms.txt` (+ `llms-full.txt` when enabled) | `site.tags` |
| Garden tags | `/garden/tags/:name/…` | `site.garden_tags` |
| Authors | `/authors/:author/…` | post `author` front matter ∩ root EntrySet |

Membership is always a subset of the root `jekyll-llm-sidecars` entry list (`include_pages`, `included_collections`, `excluded_globs`, and front matter `create_llm_sidecars: false`). Paths soft-read `jekyll-archives` / `autopages.authors` permalinks when present.

Tag scopes (post and garden) omit taxonomy entries that fail `NavigationalTags.keep?`, so singleton tags do not get orphan `llms.txt` beside non-existent archive pages. Author scopes are unchanged.
