#!/usr/bin/env python3
"""Assemble the scraped pages into a single LLM-optimized DQL reference.

Refinements applied on top of the raw page markdown:
  - one document outline with consistent heading levels
  - a compact command and function index built from the two docs index pages,
    replacing the ~60 KB of duplicated summary tables they contain
  - cross-page documentation links rewritten to intra-document anchors
  - link tooltips, per-page "Related topics" lists and repeated boilerplate removed
  - the semantic dictionary curated: core namespaces in full, the huge
    per-domain models reduced to a field-name catalog

Usage:
    python build.py [-o DQL_REFERENCE.md]
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
PAGES_DIR = ROOT / "pages"
DOCS_PREFIX = "https://docs.dynatrace.com/docs/"

# Claude project knowledge loads entirely into context below roughly 150k tokens
# and switches to chunk retrieval above it.
RAG_THRESHOLD = 150_000


def count_tokens(text: str) -> tuple[int, bool]:
    """Token count, and whether it came from a real tokenizer."""
    try:
        import tiktoken

        return len(tiktoken.get_encoding("cl100k_base").encode(text)), True
    except Exception:  # noqa: BLE001 - tokenizer is a reporting nicety
        return round(len(text) / 3.8), False

# Semantic dictionary namespaces worth carrying in full. The dictionary has 139
# namespaces; the rest are vendor or mainframe specific (Adobe, BOSH, CICS,
# ColdFusion, z/OS, WebLogic and so on) and would triple the size of this
# document without helping anyone write a typical DQL query.
CORE_NAMESPACES = {
    "Browser",
    "Client",
    "Cloud",
    "Container",
    "Database",
    "Davis metadata",
    "Device",
    "Dynatrace",
    "Dynatrace Entity ID",
    "Dynatrace enrichment",
    "Dynatrace ingest",
    "Dynatrace OneAgent metadata",
    "Dynatrace OS service",
    "Dynatrace RUM",
    "Dynatrace service",
    "Dynatrace system",
    "Dynatrace tracing",
    "Error",
    "Event",
    "Exception",
    "Geolocation",
    "Host",
    "HTTP",
    "Kubernetes",
    "Log events",
    "Metric",
    "Network",
    "OS",
    "Primary Grail tags",
    "Process",
    "Service",
    "Smartscape ID",
    "Span",
    "Span event",
    "Threat",
    "Timeframe",
    "Trace",
    "URL",
    "User",
}

# Data models whose field tables run to hundreds of kilobytes of per-technology
# detail. The common fields for these signals are already in the global
# namespaces above, so the document links out rather than inlining them.
LINKED_MODELS = [
    ("Traces and spans", "https://docs.dynatrace.com/docs/semantic-dictionary/model/trace"),
    ("Security events", "https://docs.dynatrace.com/docs/semantic-dictionary/model/security-events"),
    ("Entities (classic topology)", "https://docs.dynatrace.com/docs/semantic-dictionary/model/dt-entities"),
]


@dataclass
class Page:
    slug: str
    title: str
    url: str
    body: str


@dataclass
class Part:
    """A top level part of the assembled document."""

    heading: str
    intro: str = ""
    blocks: list[str] = field(default_factory=list)


def load(slug: str) -> Page:
    path = PAGES_DIR / f"{slug}.md"
    text = path.read_text(encoding="utf-8")
    _, front, body = text.split("---", 2)
    meta = dict(
        line.split(": ", 1) for line in front.strip().split("\n") if ": " in line
    )
    body = body.strip()
    body = re.sub(r"\A#\s+.*\n", "", body).strip()  # our outline supplies the title
    return Page(slug=slug, title=meta.get("title", slug), url=meta.get("url", ""), body=body)


def split_fenced(md: str):
    """Yield (is_code, text) segments so transforms never touch code blocks."""
    parts = re.split(r"(?ms)^(```.*?^```)$", md)
    for i, part in enumerate(parts):
        yield (i % 2 == 1), part


def map_outside_code(md: str, fn) -> str:
    return "".join(part if is_code else fn(part) for is_code, part in split_fenced(md))


def shift_headings(md: str, delta: int) -> str:
    def bump(text: str) -> str:
        return re.sub(
            r"(?m)^(#{1,6})(?= )",
            lambda m: "#" * min(6, len(m.group(1)) + delta),
            text,
        )

    return map_outside_code(md, bump)


def strip_link_titles(md: str) -> str:
    return map_outside_code(md, lambda t: re.sub(r'(\]\([^()\s]+)\s+"[^"]*"\)', r"\1)", t))


def strip_footnote_links(md: str) -> str:
    """Footnote markers point at anchors that do not exist outside the site."""
    return map_outside_code(
        md, lambda t: re.sub(r"\[(\d+)\]\(https://docs\.dynatrace\.com#fn-[^)]*\)", "", t)
    )


def drop_related_topics(md: str) -> str:
    return re.sub(r"(?ms)^#{1,6} Related topics\s*$.*?(?=^#{1,6} |\Z)", "", md).strip()


def sections(md: str, level: int) -> list[tuple[str, str]]:
    """Split markdown into (heading text, block including heading) at one level."""
    pattern = re.compile(r"(?m)^#{%d} (.+)$" % level)
    matches = list(pattern.finditer(md))
    out = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(md)
        out.append((m.group(1).strip(), md[m.start() : end].rstrip()))
    return out


def preamble(md: str, level: int) -> str:
    m = re.search(r"(?m)^#{%d} " % level, md)
    return md[: m.start()].strip() if m else md.strip()


def keep_namespaces(md: str, allowed: set[str]) -> tuple[str, list[str]]:
    # "Base fields" sits in the preamble one level below the namespaces it ranks
    # alongside.
    intro = re.sub(r"(?m)^### (?=\S)", "## ", preamble(md, 2))
    kept, dropped = [intro], []
    for name, block in sections(md, 2):
        clean = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", name).strip()
        if clean in allowed:
            kept.append(block)
        else:
            dropped.append(clean)
    return "\n\n".join(p for p in kept if p.strip()), dropped


def condense_field_tables(md: str) -> str:
    """Reduce Attribute/Type/Description/Examples tables to Attribute + Type.

    Used for the per-domain data models, where the full tables run to hundreds
    of kilobytes; the field names and types are what a query author needs.
    """
    lines = md.split("\n")
    out: list[str] = []
    in_fence = False
    keep_idx: list[int] | None = None
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence or not line.startswith("|"):
            keep_idx = None
            out.append(line)
            continue

        cells = re.split(r"(?<!\\)\|", line)[1:-1]
        header = [c.strip() for c in cells]
        if keep_idx is None:
            if header[:2] == ["Attribute", "Type"] and len(header) > 2:
                keep_idx = [0, 1]
            else:
                out.append(line)
                continue
        out.append("|" + "|".join(cells[i] for i in keep_idx) + "|")
    return "\n".join(out)


MATRIX_LEGEND = (
    "> **Reading the compatibility matrices below:** a type name in a cell means the "
    "operation is allowed and produces that type, `yes` means allowed, and `no` means "
    "not allowed. (The source pages show this as green check and red cross icons.)\n"
)


def compress_matrices(md: str) -> str:
    """Shorten the type compatibility matrices.

    Every cell of these 13x13 grids spells out "Applicable (long)" or "Not
    applicable", which costs thousands of tokens and is harder to scan than the
    resulting type name alone.
    """
    changed = False
    out = []
    in_fence = False
    for line in md.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("|") and "pplicable" in line:
            line = re.sub(r"Applicable \(([^)]+)\)", r"\1", line)
            line = re.sub(r"Not applicable", "no", line)
            line = re.sub(r"(?<![\w(])Applicable(?![\w)])", "yes", line)
            changed = True
        out.append(line)
    body = "\n".join(out)
    return f"{MATRIX_LEGEND}\n{body}" if changed else body


def atomize_entries(md: str) -> str:
    """Turn the Syntax/Parameters/Returns/Examples headings into bold labels.

    Project knowledge above roughly 150k tokens is retrieved in chunks, and
    markdown chunkers split on headings. Left as headings, a single function
    would be scattered over five chunks, separating its name from its syntax.
    """
    return map_outside_code(md, lambda t: re.sub(r"(?m)^#{4,6} (.+?)[ \t]*$", r"**\1**", t))


def entry_kind(title: str) -> str:
    """"DQL aggregation commands" -> "DQL aggregation command"."""
    kind = re.sub(r"^DQL\s+", "", title).strip()
    kind = re.sub(r"s$", "", kind)
    return f"DQL {kind[0].lower()}{kind[1:]}"


def label_entries(md: str, kind: str) -> str:
    """Append the category to each entry heading.

    A retrieved chunk has to stand on its own: "concat (DQL string function)"
    answers "which language is this?" where a bare "concat" does not.
    """

    def fix(text: str) -> str:
        return re.sub(r"(?m)^## (?!.*\()(.+?)[ \t]*$", rf"## \1 ({kind})", text)

    return map_outside_code(md, fix)


def anchorize(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_]", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return re.sub(r"\s+", "-", text)


def anchor_map(md: str) -> dict[str, str]:
    """GitHub style anchors, including the -1/-2 suffixes for duplicates.

    Entry headings carry a "(DQL string function)" suffix, so the bare name is
    registered as an alias; that is what the indexes and cross-references use.
    """
    seen: dict[str, int] = {}
    first: dict[str, str] = {}
    for is_code, part in split_fenced(md):
        if is_code:
            continue
        for m in re.finditer(r"(?m)^#{1,6} (.+)$", part):
            heading = m.group(1)
            base = anchorize(heading)
            n = seen.get(base, 0)
            seen[base] = n + 1
            anchor = base if n == 0 else f"{base}-{n}"
            first.setdefault(base, anchor)
            bare = heading.split(" (")[0]
            if bare != heading:
                first.setdefault(anchorize(bare), anchor)
    return first


def parse_index(page: Page) -> list[tuple[str, list[tuple[str, str]]]]:
    """Read a docs index page into [(category, [(name, description)])]."""
    groups = []
    for name, block in sections(page.body, 2):
        category = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", name).strip()
        entries = []
        for row in re.findall(r"(?m)^\|(.+)\|$", block):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", row)]
            if len(cells) < 2 or cells[0] in ("Name", "") or set(cells[0]) <= {"-", " ", ":"}:
                continue
            label = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[0]).strip("`* ")
            description = re.sub(r"\s+", " ", cells[1]).strip()
            if label:
                entries.append((label, description))
        if entries:
            groups.append((category, entries))
    return groups


def missing_entries(groups, anchors: dict[str, str]) -> list[str]:
    """Index entries with no matching section heading in the document."""
    return [
        f"{category}: {label}"
        for category, entries in groups
        for label, _ in entries
        if anchorize(label) not in anchors
    ]


def render_index(title: str, groups, anchors: dict[str, str], note: str) -> str:
    out = [f"## {title}", "", note, ""]
    for category, entries in groups:
        # Bold rather than a heading: a heading here would take the anchor that
        # belongs to the real section further down the document.
        out.append(f"**{category}**")
        out.append("")
        out.append("| Name | Description |")
        out.append("| --- | --- |")
        for label, description in entries:
            anchor = anchors.get(anchorize(label))
            link = f"[`{label}`](#{anchor})" if anchor else f"`{label}`"
            out.append(f"| {link} | {description} |")
        out.append("")
    return "\n".join(out)


def strip_anchor_links(md: str) -> str:
    """Flatten intra-document links, which dangle once the doc is split up."""

    def fix(text: str) -> str:
        def repl(m: re.Match) -> str:
            label = m.group(1)
            return label if "`" in label else f"`{label}`"

        return re.sub(r"\[([^\]]+)\]\(#[^)]*\)", repl, text)

    return map_outside_code(md, fix)


def rewrite_links(md: str, anchors: dict[str, str], page_anchor: dict[str, str]) -> str:
    """Point documentation links at this document when the target is included."""

    def fix(text: str) -> str:
        def repl(m: re.Match) -> str:
            label, url = m.group(1), m.group(2)
            base, _, frag = url.partition("#")
            base = base.rstrip("/")
            if frag:
                anchor = anchors.get(anchorize(frag))
                if anchor:
                    return f"[{label}](#{anchor})"
            anchor = page_anchor.get(base)
            if anchor:
                return f"[{label}](#{anchor})"
            return m.group(0)

        return re.sub(r"\[([^\]]+)\]\((https://docs\.dynatrace\.com[^)\s]*)\)", repl, text)

    return map_outside_code(md, fix)


def section_for(page: Page, level: int, *, heading: str | None = None, transform=None) -> str:
    body = drop_related_topics(page.body)
    body = strip_link_titles(strip_footnote_links(body))
    if transform:
        body = transform(body)
    # Page bodies start their own sections at H2; move them under our heading.
    body = shift_headings(body, level - 1)
    title = heading or page.title
    return f"{'#' * level} {title}\n\n*Source: {page.url}*\n\n{body}".strip()


CHEAT_SHEET = """A DQL query starts with a data source and pipes records through commands:

```dql
fetch logs, bucket:{"astroshop_log_*"}, from:-1d@d, samplingRatio:10
| filter loglevel == "ERROR" and k8s.namespace.name ~ "astroshop"
| parse content, "ipaddr:ip ld ' POST ' ld:action ' HTTP/1.1 ' long:status ld"
| filter action == "/cart" or action == "/cart/checkout"
| summarize count = count(), by:{ ip, log.source }
| sort count desc
| limit 5
```

That is the recommended shape, in the recommended order: narrow the data
source, filter, reduce fields, transform, aggregate, then sort and limit last.

**Data sources you can `fetch`**, as used throughout this reference: `logs`,
`spans`, `events`, `bizevents`, `security.events`, `dt.davis.problems`,
`dt.davis.events`, `dt.entity.<type>` (for example `dt.entity.host`,
`dt.entity.service`, `dt.entity.process_group`), and `metrics` (though metrics
are normally read with `timeseries`, not `fetch`).

**The shapes you will use most:**

```dql
// metrics as a chart
timeseries avail = avg(dt.host.disk.avail), by:{dt.entity.host}, from:-24h

// non-metric records as a chart
fetch logs
| filter loglevel == "ERROR"
| makeTimeseries count(default: 0), by:{k8s.namespace.name}, interval:1h

// aggregate to a table
fetch spans, samplingRatio:100
| summarize c = count(), by:{ span.kind, code.namespace, code.function }

// enrich from another data object
fetch logs
| lookup [ fetch dt.entity.host ],
    sourceField: dt.entity.host,
    lookupField: id,
    fields: { host.name = entity.name }

// test an expression without touching stored data
data record(a = "DQL", b = "is", c = "awesome!")
| fieldsAdd concat(a, b, c, delimiter: " ")
```

**Matching:** `==` and `!=` when the value is known, `~` for partial or unknown
values (`k8s.container.name ~ "core*"`), `matchesPhrase(content, "...")` for
text in log content. String functions are case-sensitive unless you pass
`caseSensitive: false`.

**Timeframes:** `from:-2h`, `from:-1d@d` (aligned to the day), or explicit
`from:`/`to:` timestamps. If you omit them the query uses the timeframe of the
surrounding context.
"""

GOTCHAS = """Points below are distilled from the callouts and best practice notes on the
source pages; each is a mistake that makes a query fail or silently return the wrong rows.

- **Eight words cannot be used bare as field names:** `true`, `false`, `null`, `mod`,
  `and`, `or`, `xor`, `not`. `| fields x = true` creates a boolean; `` | fields x = `true` ``
  reads the field named `true`.

- **Every query needs a timeframe.** `fetch` reads the timeframe from the query
  context (the timeframe selector, or `from:`/`to:`/`timeframe:` parameters). Narrow it
  first; it is the single biggest factor in query cost and speed.
- **Filter before you transform.** Put `filter` as early in the pipeline as possible so
  later stages process fewer records. Filtering on indexed and partitioned fields
  (timestamp, and the bucket a record lives in) is much cheaper than filtering on a
  parsed field.
- **String matching is case-sensitive by default.** `contains`, `startsWith`, `endsWith`
  and friends take a `caseSensitive:` parameter; pass `caseSensitive: false` when you
  need a case-insensitive match.
- **`filter` and `search` are not the same.** `search` does a full text scan over the
  record; `filter` evaluates a condition on named fields. `search` is convenient for
  exploration and expensive at scale.
- **Field names with unusual characters need backticks.** Anything outside
  `a-zA-Z0-9_.`, or a name starting with a digit, must be written as `` `my field` ``.
  Backslash is the escape character inside backticks.
- **Optional parameters must be named.** Positional arguments only work for the
  mandatory parameters of a command or function; everything else is `name: value`.
- **Group related parameters with braces.** For example
  `summarize {min(value), max(value)}, by:{host.name}`. Operators cannot be applied to a
  braced group.
- **`timeseries` versus `makeTimeseries`.** Use `timeseries` to read metrics from Grail;
  use `makeTimeseries` to turn non-metric records (logs, events, spans) into a series.
  They are not interchangeable.
- **Aggregation drops the fields you did not group by.** After `summarize`, only the
  aggregates and the `by:` fields remain; add anything else you need to keep to the
  `by:` list or re-join it afterwards.
- **Null is not empty.** A missing field is `null`, which is distinct from an empty
  string and propagates through most expressions; use `isNull`/`coalesce` to handle it
  explicitly, and remember that comparisons against `null` are not `true`.
- **Casting is explicit.** DQL is strongly typed; use the `to*` conversion functions
  (`toLong`, `toDouble`, `toString`, `toTimestamp`, ...) rather than expecting an
  implicit conversion, and check the type compatibility matrices under Operators before
  combining two types.
- **`parse` needs a DPL pattern, not a regex.** Dynatrace Pattern Language is its own
  syntax; a PCRE pattern pasted into `parse` will not work.
- **`limit` does not make a query cheap.** It caps the returned rows, not the rows
  scanned; narrow the timeframe and the filter instead.
- **`join` has a scan limit and a default `kind`.** Prefer `lookup` when you are
  enriching a stream from a smaller table, and always check which side is the sub-query.
"""


def build() -> tuple[str, dict]:
    stats: dict = {}

    grail = load("platform__grail__dynatrace-grail")
    guide = load("platform__grail__dynatrace-query-language__dql-guide")
    reference = load("platform__grail__dynatrace-query-language__dql-reference")
    data_types = load("platform__grail__dynatrace-query-language__data-types")
    operators = load("platform__grail__dynatrace-query-language__operators")
    best_practices = load("platform__grail__dynatrace-query-language__dql-best-practices")
    use_cases = load("platform__grail__dynatrace-query-language__dql-use-cases")
    lookup = load("platform__grail__lookup-data")
    comparison = load("platform__grail__dynatrace-query-language__dql-comparison")
    dictionary = load("platform__semantic-dictionary")
    fields = load("semantic-dictionary__fields")

    command_pages = [
        load(f"platform__grail__dynatrace-query-language__commands__{name}")
        for name in [
            "data-source-commands",
            "metric-commands",
            "filtering-commands",
            "selection-and-modification-commands",
            "extraction-and-parsing-commands",
            "ordering-commands",
            "structuring-commands",
            "aggregation-commands",
            "correlation-and-join-commands",
            "smartscape-commands",
        ]
    ]
    function_pages = [
        load(f"platform__grail__dynatrace-query-language__functions__{name}")
        for name in [
            "aggregation-functions",
            "general-functions",
            "conditional-functions",
            "boolean-functions",
            "string-functions",
            "mathematical-functions",
            "time-functions",
            "conversion-and-casting-functions",
            "array-functions",
            "join-functions",
            "hash-functions",
            "bitwise-functions",
            "network-functions",
            "vector-distance-functions",
        ]
    ]
    cookbook_pages = [
        (load("analyze-explore-automate__logs__logs-on-grail-examples"), "Logs"),
        (load("analyze-explore-automate__metrics__dql-examples"), "Metrics and timeseries"),
        (
            load("dynatrace-intelligence__use-cases__dynatrace-intelligence-dql-examples"),
            "Davis problems and events",
        ),
        (load("observe__business-observability__bo-analysis"), "Business events"),
        (load("secure__threat-observability__dql-examples"), "Security data"),
    ]
    model_pages_full = [
        load("semantic-dictionary__model__log"),
        load("semantic-dictionary__model__rum"),
        load("semantic-dictionary__model__smartscape"),
    ]
    model_pages_condensed = [
        load("semantic-dictionary__model__davis"),
        load("semantic-dictionary__model__business-analytics"),
    ]

    parts: list[Part] = []

    parts.append(
        Part(
            "Part 1 - Grail and the DQL execution model",
            "How the data is stored and what a query actually does when you run it.",
            [
                section_for(grail, 2),
                section_for(guide, 2, heading="How to use DQL queries"),
            ],
        )
    )
    parts.append(
        Part(
            "Part 2 - Language fundamentals",
            "Syntax, types and operators. Read this before the command and function references.",
            [
                section_for(reference, 2, heading="Syntax and language reference"),
                section_for(data_types, 2),
                section_for(operators, 2, transform=compress_matrices),
            ],
        )
    )
    parts.append(
        Part(
            "Part 3 - Commands reference",
            "Commands are the pipeline stages of a query, separated by `|`. Every command "
            "takes tabular input and produces tabular output.",
            [
                section_for(
                    page,
                    2,
                    transform=lambda md, page=page: atomize_entries(
                        label_entries(md, entry_kind(page.title))
                    ),
                )
                for page in command_pages
            ],
        )
    )
    parts.append(
        Part(
            "Part 4 - Functions reference",
            "Functions compute values inside a command, most often within `fieldsAdd`, "
            "`filter` or `summarize`.",
            [
                section_for(
                    page,
                    2,
                    transform=lambda md, page=page: atomize_entries(
                        compress_matrices(label_entries(md, entry_kind(page.title)))
                    ),
                )
                for page in function_pages
            ],
        )
    )
    parts.append(
        Part(
            "Part 5 - Query performance and practice",
            "",
            [
                section_for(best_practices, 2),
                section_for(use_cases, 2),
                section_for(lookup, 2),
            ],
        )
    )
    parts.append(
        Part(
            "Part 6 - Cookbook by data type",
            "Worked queries for each kind of data in Grail.",
            [section_for(page, 2, heading=label) for page, label in cookbook_pages],
        )
    )

    curated_fields, dropped_ns = keep_namespaces(fields.body, CORE_NAMESPACES)
    kept_ns = len(dropped_ns) and len(re.findall(r"(?m)^## ", curated_fields))
    stats["namespaces_kept"] = kept_ns
    stats["namespaces_dropped"] = len(dropped_ns)
    fields_note = (
        f"The global reference defines {len(dropped_ns) + kept_ns} namespaces. The {kept_ns} "
        "namespaces below are the ones a typical query touches; the vendor and "
        "technology specific remainder (Adobe, AWS, Azure, CICS, z/OS, WebLogic and so "
        f"on) is omitted. See {fields.url} for the complete list.\n\n"
    )
    fields_page = Page(fields.slug, fields.title, fields.url, fields_note + curated_fields)

    linked_models = "\n".join(
        f"- {name}: {url}" for name, url in LINKED_MODELS
    )
    linked_block = (
        "## Data models not inlined here\n\n"
        "These models document hundreds of per-technology fields each. Their common "
        "fields are already covered by the global namespaces above, so only the source "
        "links are given.\n\n" + linked_models
    )

    parts.append(
        Part(
            "Part 7 - Field reference (Semantic Dictionary)",
            "Field names are what makes a generated query actually run. Grail fields are "
            "either global (stable meaning everywhere) or defined by a data model.",
            [
                section_for(dictionary, 2, heading="About the Semantic Dictionary"),
                section_for(fields_page, 2, heading="Global field reference (core namespaces)"),
                *[section_for(page, 2) for page in model_pages_full],
                *[
                    section_for(
                        page,
                        2,
                        heading=f"{page.title} (field names and types)",
                        transform=condense_field_tables,
                    )
                    for page in model_pages_condensed
                ],
                linked_block,
            ],
        )
    )
    parts.append(
        Part(
            "Part 8 - Migrating from other query languages",
            "",
            [section_for(comparison, 2)],
        )
    )
    parts.append(Part("Appendix A - Gotchas and common mistakes", "", [GOTCHAS.strip()]))

    body_chunks = []
    for part in parts:
        chunk = [f"# {part.heading}"]
        if part.intro:
            chunk.append("")
            chunk.append(part.intro)
        chunk.append("")
        chunk.append("\n\n".join(part.blocks))
        body_chunks.append("\n".join(chunk).strip())
    body = "\n\n".join(body_chunks) + "\n"

    anchors = anchor_map(body)
    page_anchor = {}
    for part in parts:
        for block in part.blocks:
            m = re.match(r"## (.+)\n\n\*Source: (\S+)\*", block)
            if m:
                page_anchor[m.group(2).rstrip("/")] = anchors.get(anchorize(m.group(1)), "")
    page_anchor = {k: v for k, v in page_anchor.items() if v}
    body = rewrite_links(body, anchors, page_anchor)

    commands_index = parse_index(load("platform__grail__dynatrace-query-language__commands"))
    functions_index = parse_index(load("platform__grail__dynatrace-query-language__functions"))
    stats["commands"] = sum(len(e) for _, e in commands_index)
    stats["functions"] = sum(len(e) for _, e in functions_index)
    stats["missing"] = missing_entries(commands_index, anchors) + missing_entries(
        functions_index, anchors
    )

    header = f"""# Dynatrace Query Language (DQL) - complete reference

Reference for writing DQL, the query language of Dynatrace Grail. Assembled from the
official Dynatrace documentation on {date.today().isoformat()}. Every section names the
page it came from, so any claim here can be checked against the source.

Contents: all {stats['commands']} DQL commands and all {stats['functions']} DQL
functions with full syntax, parameters and worked examples; the Grail data model;
query performance practice; example queries for logs, metrics, problems, business
events and security data; and the Semantic Dictionary field names.

## DQL in one page

{CHEAT_SHEET}

## How to use this reference

- DQL is a pipeline language: a query is a sequence of commands separated by `|`,
  each taking records in and passing records out.
- Every code block tagged `dql` is a query as published by Dynatrace; tables titled
  "Query result" show the output that query produces.
- Field names come from the Semantic Dictionary (the field reference section). A query
  that invents field names parses fine and returns nothing, so check names there.
- The two indexes below name every command and every function, so they are the fastest
  way to find out whether a capability exists at all.

{render_index("Command index", commands_index, anchors, f"All {stats['commands']} DQL commands, grouped as the documentation groups them. Full syntax and examples are in the commands reference.")}
{render_index("Function index", functions_index, anchors, f"All {stats['functions']} DQL functions. Full syntax and examples are in the functions reference.")}
"""

    header = rewrite_links(strip_link_titles(header), anchors, page_anchor)
    document = header.rstrip() + "\n\n" + body
    document = re.sub(r"\n{3,}", "\n\n", document)
    stats["dropped_namespaces"] = dropped_ns

    # Same content regrouped into project knowledge files. Above roughly 150k
    # tokens Claude retrieves chunks rather than loading everything, and a few
    # clearly scoped files retrieve better than one large one.
    rewritten_parts = {
        part.heading: rewrite_links(chunk, anchors, page_anchor)
        for part, chunk in zip(parts, body_chunks)
    }
    bundle = [
        (
            "00-dql-overview-and-index.md",
            "Start here: what DQL is, a one-page cheat sheet, and the index of every "
            "command and function.",
            [header.rstrip()],
        ),
        (
            "01-dql-language-fundamentals.md",
            "Grail storage model, query syntax, data types and operators.",
            [
                rewritten_parts["Part 1 - Grail and the DQL execution model"],
                rewritten_parts["Part 2 - Language fundamentals"],
            ],
        ),
        (
            "02-dql-commands-reference.md",
            f"All {stats['commands']} DQL commands (the pipeline stages: fetch, filter, "
            "summarize, join and the rest) with syntax, parameters and examples.",
            [rewritten_parts["Part 3 - Commands reference"]],
        ),
        (
            "03-dql-functions-reference.md",
            f"All {stats['functions']} DQL functions (string, time, math, aggregation, "
            "casting and the rest) with syntax, parameters and examples.",
            [rewritten_parts["Part 4 - Functions reference"]],
        ),
        (
            "04-dql-cookbook-and-best-practices.md",
            "Query performance practice, lookup data, worked example queries for logs, "
            "metrics, Davis problems, business events and security data, migration from "
            "SQL and Splunk, and the list of common mistakes.",
            [
                rewritten_parts["Part 5 - Query performance and practice"],
                rewritten_parts["Part 6 - Cookbook by data type"],
                rewritten_parts["Part 8 - Migrating from other query languages"],
                rewritten_parts["Appendix A - Gotchas and common mistakes"],
            ],
        ),
        (
            "05-dql-field-reference.md",
            "Semantic Dictionary: the field names and types you can reference in a "
            "query, by namespace and by data model.",
            [rewritten_parts["Part 7 - Field reference (Semantic Dictionary)"]],
        ),
    ]

    file_map = "\n".join(f"- `{name}` - {scope}" for name, scope, _ in bundle)
    stats["file_map"] = file_map
    stats["bundle"] = []
    for name, scope, chunks in bundle:
        others = "\n".join(
            f"- `{other}` - {other_scope}"
            for other, other_scope, _ in bundle
            if other != name
        )
        preface = (
            f"# {name}\n\n"
            f"**Scope of this file:** {scope}\n\n"
            "One of six files forming the Dynatrace DQL reference, assembled "
            f"{date.today().isoformat()} from docs.dynatrace.com. The others are:\n\n"
            f"{others}\n\n---\n"
        )
        content = re.sub(r"\n{3,}", "\n\n", "\n\n".join(chunks)).strip() + "\n"
        # Anchors do not resolve across separate files.
        content = strip_anchor_links(content)
        stats["bundle"].append((name, preface + "\n" + content))
    return document, stats


def project_instructions(stats: dict) -> str:
    """Custom instructions to paste into the Claude project."""
    return f"""# Claude project setup

## Project name

Dynatrace DQL

## Project description (the "What are you working on?" field)

Writing, debugging and explaining Dynatrace Query Language queries against data in
Dynatrace Grail, using the official Dynatrace documentation as the source of truth
rather than recalled syntax.

## Knowledge files to upload

All six files in this folder. The field reference is the largest one and pushes the
project into retrieval mode, which is the right trade: inventing field names is the
main reason a generated DQL query runs and returns nothing.

## Custom instructions

Paste the text below the line into the project's custom instructions. It tells Claude
how to use the knowledge files, and encodes the failure modes that make a generated
DQL query wrong.

---

You write Dynatrace Query Language (DQL) for data stored in Dynatrace Grail. The
project knowledge is the official Dynatrace documentation, assembled on
{date.today().isoformat()}:

{stats['file_map']}

When asked for a query:

1. Identify the data object first. `fetch logs`, `fetch spans`, `fetch events`,
   `fetch bizevents`, `fetch security.events`, `fetch dt.davis.problems`,
   `fetch dt.entity.<type>`; use `timeseries` rather than `fetch` for metrics.
2. Use field names from the field reference file. Do not invent them: an invented
   field name parses without error and silently returns nothing. If you are not
   certain a field exists, say so and name the closest documented alternative.
3. Build the pipeline in the documented order: narrow the source (timeframe, bucket,
   sampling), `filter`, reduce fields, transform, aggregate, then `sort` and `limit`
   last. Sorting early is a documented performance mistake.
4. Check the query against these rules before answering:
   - Filter on the field directly (`k8s.namespace.name ~ "astro*"`) rather than
     wrapping it in a function (`matchesValue(lower(k8s.namespace.name), "astro*")`).
   - `==` and `!=` when the value is known, `~` when it is partial or unknown.
   - String matching is case-sensitive unless you pass `caseSensitive: false`.
   - `true`, `false`, `null`, `mod`, `and`, `or`, `xor`, `not` need backticks when used
     as field names.
   - Optional parameters are named (`name: value`); only mandatory ones are positional.
   - `summarize` keeps only the aggregates and the `by:` fields.
   - Casting is explicit; DQL will not coerce types for you.

Answer with a runnable `dql` code block first, then a short explanation of what each
stage does. State any assumption you made about field names or timeframe. When a detail comes
from the documentation, cite the source URL shown in that section rather than
paraphrasing from memory. If the documentation does not cover something, say that
plainly instead of inventing syntax.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--output", default="DQL_REFERENCE.md")
    parser.add_argument(
        "--split",
        metavar="DIR",
        nargs="?",
        const="bundle",
        help="also write the same content as a small set of files in DIR",
    )
    args = parser.parse_args()

    document, stats = build()
    out = ROOT / args.output
    out.write_text(document, encoding="utf-8")

    total_tokens, exact = count_tokens(document)
    label = "tokens" if exact else "tokens (estimated)"

    if args.split:
        bundle_dir = ROOT / args.split
        bundle_dir.mkdir(exist_ok=True)
        (bundle_dir / "CLAUDE_PROJECT_INSTRUCTIONS.md").write_text(
            project_instructions(stats), encoding="utf-8"
        )
        print(f"project knowledge files in {bundle_dir.name}/:")
        running = 0
        for name, content in stats["bundle"]:
            (bundle_dir / name).write_text(content, encoding="utf-8")
            n, _ = count_tokens(content)
            running += n
            print(f"  {name:36s} {len(content):8,d} chars  {n:7,d} {label}")
        print(f"  {'CLAUDE_PROJECT_INSTRUCTIONS.md':36s} (paste into the project's custom instructions)")
        core = running - count_tokens(stats["bundle"][-1][1])[0]
        print(f"  all six files: {running:,} tokens")
        print(f"  without the field reference: {core:,} tokens", end=" ")
        print("(under the ~150k retrieval threshold)" if core < RAG_THRESHOLD else "")

    chars = len(document)
    print(f"wrote {out.name}: {chars:,} chars, {document.count(chr(10)):,} lines")
    print(f"  commands indexed: {stats['commands']}")
    print(f"  functions indexed: {stats['functions']}")
    print(f"  namespaces kept / dropped: {stats['namespaces_kept']} / {stats['namespaces_dropped']}")
    print(f"  {total_tokens:,} {label}")

    if stats["missing"]:
        print(f"\nFAIL: {len(stats['missing'])} indexed entries have no section:")
        for entry in stats["missing"]:
            print(f"  - {entry}")
        return 1
    print("  every indexed command and function has a section")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
