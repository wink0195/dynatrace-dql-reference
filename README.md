# Dynatrace DQL reference builder

Scrapes the official Dynatrace Query Language documentation and refines it into
`DQL_REFERENCE.md`, a single self-contained reference intended to be uploaded to an
LLM as source material.

## Setup

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python scrape.py            # fetch (cached) + convert 51 pages to pages/*.md
python build.py             # assemble DQL_REFERENCE.md
python build.py --split     # additionally write the same content to bundle/
python qa.py                # structural checks on pages/*.md
python qa.py DQL_REFERENCE.md
```

To refresh against newer documentation, run `python scrape.py --refetch` and rebuild.
`python scrape.py --only string-functions` re-runs a single page, which is useful when
changing the HTML to markdown conversion.

## How it works

`urls.txt` holds the page set: all 34 pages under
`/docs/platform/grail/dynatrace-query-language` (taken from the docs sitemap), plus the
Grail storage model, lookup data, the per-datatype query cookbooks, and the Semantic
Dictionary field references.

`scrape.py` caches raw HTML in `raw/` and converts each page to markdown in `pages/`.
The pages are server rendered, so no browser is needed, but the conversion has to
handle a few site-specific things: code snippets are rebuilt from their per-line
`div.token-line` markup, compatibility matrices encode their meaning in icon images
whose alt text is the only content, screenshots are dropped together with their
captions, and a lot of block-level prose is wrapped in inline spans that need blank
lines reinserted around it.

`build.py` assembles the pages into one outline, condenses the two documentation index
pages into a compact command and function index, rewrites cross-page documentation
links into intra-document anchors, shortens the type compatibility matrices, and
curates the Semantic Dictionary down to the 40 namespaces a typical query touches. It
fails if any indexed command or function has no section in the output.

## Output

- `DQL_REFERENCE.md` - about 787 KB, roughly 210k tokens: 31 commands, 217 functions,
  623 example queries.
- `bundle/` - the same content as six scoped files plus
  `CLAUDE_PROJECT_INSTRUCTIONS.md`. This is what to upload to a Claude project.
- `pages/` - the per-page markdown, including the three large data model pages
  (traces, security events, entities) that are linked rather than inlined in the
  assembled reference.

## Uploading to a Claude project

Project files are capped at 30MB each, so size is not the constraint; the context
window is. Below roughly 150k tokens of project knowledge Claude loads every file on
every prompt, and above it Claude switches to retrieving chunks. That threshold decides
what to upload:

| What to upload | Tokens | Behaviour |
| --- | --- | --- |
| Files 00-03 (language only) | ~120k | Everything stays in context |
| Files 00-04 (adds the cookbook) | ~149k | Everything stays in context, no headroom |
| All six files | ~208k | Chunk retrieval |

Paste `bundle/CLAUDE_PROJECT_INSTRUCTIONS.md` into the project's custom instructions.
It maps the files, tells Claude to take field names from the field reference rather
than inventing them, and lists the rules that make a generated query wrong.

The build makes the content survive chunk retrieval: each command and function entry is
one contiguous block under a self-describing heading such as
`### summarize (DQL aggregation command)`, rather than a name split away from its syntax
and parameters by intervening headings. Intra-document links are flattened in the
bundle, since anchors do not resolve across separate files.
