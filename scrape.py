#!/usr/bin/env python3
"""Fetch the Dynatrace DQL documentation pages and convert them to clean markdown.

Raw HTML is cached in raw/ so that re-running only the markdown conversion costs
nothing. Extracted markdown lands in pages/<slug>.md with a small front matter
block that build.py uses to assemble the final reference.

Usage:
    python scrape.py                 # fetch (using cache) + extract all pages
    python scrape.py --refetch       # ignore the HTML cache
    python scrape.py --only string-functions dql-reference
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter

BASE = "https://docs.dynatrace.com"
ROOT = Path(__file__).parent
RAW_DIR = ROOT / "raw"
PAGES_DIR = ROOT / "pages"
URLS_FILE = ROOT / "urls.txt"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
REQUEST_DELAY = 1.0

# Chrome inside the article body. The h1 also carries the `search-exclude` class,
# so removal has to be keyed on these specific testids rather than that class.
DROP_TESTIDS = {"labels", "related-topics", "navbar", "footer", "breadcrumbs", "toc"}
DROP_COMPONENTS = {"Skeleton", "DynatraceCTAButton", "NavbarMenu", "Menu", "KeyboardShortcut"}
# Screenshots carry no value in a text upload, and their alt text otherwise
# leaks into the prose as a stray sentence.
DROP_TAGS = {
    "script",
    "style",
    "svg",
    "noscript",
    "button",
    "iframe",
    "form",
    "nav",
    "footer",
    "img",
    "picture",
    "source",
}


def read_urls() -> list[str]:
    urls, seen = [], set()
    for line in URLS_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line not in seen:
            seen.add(line)
            urls.append(line)
    return urls


def slug_for(url: str) -> str:
    path = url.split("/docs/", 1)[1].strip("/")
    return path.replace("/", "__")


def fetch(url: str, session: requests.Session, refetch: bool) -> str:
    cached = RAW_DIR / f"{slug_for(url)}.html"
    if cached.exists() and not refetch:
        return cached.read_text(encoding="utf-8")

    last_error: Exception | None = None
    for attempt in range(3):
        try:
            resp = session.get(url, timeout=60)
            resp.raise_for_status()
            # The server omits charset on 200s and requests then falls back to
            # latin-1, which mangles every em dash and umlaut in the docs.
            html = resp.content.decode("utf-8", errors="replace")
            if len(html) < 5000:
                raise RuntimeError(f"suspiciously small response ({len(html)} bytes)")
            cached.write_text(html, encoding="utf-8")
            time.sleep(REQUEST_DELAY)
            return html
        except Exception as exc:  # noqa: BLE001 - retry on anything transient
            last_error = exc
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"failed to fetch {url}: {last_error}")


def guess_language(code: str) -> str:
    """Every snippet on these pages is DQL unless it clearly is not."""
    stripped = code.strip()
    if stripped.startswith(("{", "[")) and stripped.endswith(("}", "]")):
        return "json"
    if stripped.startswith(("curl ", "$ ", "#!/", "kubectl ", "docker ")):
        return "bash"
    if stripped.startswith(("<?xml", "<")):
        return ""
    return "dql"


def absolutize(soup: BeautifulSoup) -> None:
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/"):
            a["href"] = BASE + href
        elif href.startswith("#"):
            a["href"] = BASE + href  # bare anchors are page-local; keep them resolvable


ICON_TESTIDS = {"icon", "content-icon"}
FIGURE_STOP_TAGS = {"body", "html", "[document]", "table", "thead", "tbody", "tr", "td", "th", "li", "ul", "ol", "pre", "blockquote"}


def inline_icon_images(soup: BeautifulSoup) -> None:
    """Replace icon images with their alt text.

    The operator and casting compatibility matrices encode their entire meaning
    in green-check / red-cross icons, so the alt text ("Applicable", "Not
    applicable") is the only thing that carries the cell's value.
    """
    for img in soup.find_all("img"):
        wrappers = [
            p for p in img.find_parents() if p.get("data-testid") in ICON_TESTIDS
        ]
        if not wrappers:
            continue
        alt = (img.get("alt") or img.get("title") or "").strip()
        wrappers[-1].replace_with(NavigableString(alt))


def bracket_tags(soup: BeautifulSoup) -> None:
    """Separate inline pill tags from the text they sit next to.

    In the semantic dictionary the stability level is a pill immediately before
    the description, which would otherwise read "stableThe time when ...".
    """
    for tag in soup.select('[data-testid="tag"]'):
        label = tag.get_text(" ", strip=True)
        tag.replace_with(NavigableString(f"({label}) " if label else ""))


def drop_figures(soup: BeautifulSoup) -> None:
    """Remove screenshot blocks including their caption.

    The caption lives in a sibling div of the image, so dropping the img alone
    would leave an orphaned sentence glued to the following paragraph. Climbing
    stops at table cells and list items so a decorative image can never take a
    row of real content with it.
    """
    block_tags = ["pre", "table", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol"]
    for img in soup.find_all(["img", "picture"]):
        if img.parent is None:
            continue
        block = img
        for _ in range(4):
            parent = block.parent
            if parent is None or parent.name in FIGURE_STOP_TAGS:
                break
            if parent.get("data-testid") in ("content-layout", "post-layout"):
                break
            if parent.find(block_tags) or parent.find(attrs={"data-testid": "code-snippet"}):
                break
            if len(parent.get_text(strip=True)) > 300:
                break
            block = parent
        block.decompose()


def rebuild_code_snippets(soup: BeautifulSoup) -> None:
    """Turn syntax-highlighted snippets back into real <pre> blocks.

    Each source line is its own div.token-line, so get_text() on the snippet
    would collapse a multi-line query into one line.
    """
    for snippet in soup.select('[data-testid="code-snippet"]'):
        lines = [line.get_text() for line in snippet.select("div.token-line")]
        if not lines:
            pre = snippet.find("pre")
            code = pre.get_text() if pre else snippet.get_text()
        else:
            code = "\n".join(lines)
        code = "\n".join(ln.rstrip() for ln in code.split("\n")).strip("\n")
        if not code.strip():
            snippet.decompose()
            continue

        new_pre = soup.new_tag("pre")
        new_pre["data-lang"] = guess_language(code)
        new_pre.string = code
        snippet.replace_with(new_pre)


def flatten_callouts(soup: BeautifulSoup) -> None:
    """Render note/tip/warning boxes as blockquotes with a bold kind label."""
    for callout in soup.select('[data-testid="callout"]'):
        icon = callout.select_one('[data-testid="callout:icon"]')
        kind = (icon.get("title") if icon else None) or "note"
        title_el = callout.select_one('[data-testid="callout:title"]')
        label = title_el.get_text(strip=True) if title_el else ""
        if icon:
            icon.decompose()
        if title_el:
            title_el.decompose()

        quote = soup.new_tag("blockquote")
        strong = soup.new_tag("strong")
        strong.string = f"{kind.strip().capitalize()}{f' - {label}' if label else ''}:"
        wrapper = soup.new_tag("p")
        wrapper.append(strong)
        quote.append(wrapper)
        for child in list(callout.children):
            quote.append(child.extract())
        callout.replace_with(quote)


def flatten_expands(soup: BeautifulSoup) -> None:
    """Collapsible sections are fully present in the HTML; inline their content."""
    for details in soup.select('[data-testid="expand"]'):
        summary = details.select_one('[data-testid="expand:summary"]')
        label = summary.get_text(strip=True) if summary else ""
        if summary:
            summary.decompose()
        if label:
            para = soup.new_tag("p")
            strong = soup.new_tag("strong")
            strong.string = label
            para.append(strong)
            details.insert(0, para)
        details.unwrap()


def strip_chrome(root: Tag) -> None:
    for el in root.find_all(True):
        if not el.parent:  # already removed as part of an ancestor
            continue
        if el.name in DROP_TAGS:
            el.decompose()
            continue
        if el.get("data-testid") in DROP_TESTIDS:
            el.decompose()
            continue
        if el.get("data-dt-component") in DROP_COMPONENTS:
            el.decompose()
            continue
        if el.get("aria-hidden") == "true" and not el.get_text(strip=True):
            el.decompose()


class DocsConverter(MarkdownConverter):
    """markdownify tuned for Dynatrace docs: GFM tables and pipe-safe cells."""

    def convert_pre(self, el, text, convert_as_inline):
        if not text.strip():
            return ""
        lang = el.get("data-lang") or ""
        body = text.strip("\n")
        return f"\n\n```{lang}\n{body}\n```\n\n"

    def _cell(self, el, text) -> str:
        # DQL is full of pipes, and cells often hold code blocks or lists, both
        # of which would break a GFM table row.
        text = text.replace("```", "`").strip()
        text = re.sub(r"[ \t]*\n[ \t]*", "<br>", text)
        text = text.replace("|", "\\|")
        text = re.sub(r"(<br>)+$", "", text)
        text = re.sub(r"(<br>){2,}", "<br>", text)
        colspan = 1
        if "colspan" in el.attrs and str(el["colspan"]).isdigit():
            colspan = int(el["colspan"])
        return " " + text + " |" * colspan

    def convert_td(self, el, text, convert_as_inline):
        return self._cell(el, text)

    def convert_th(self, el, text, convert_as_inline):
        return self._cell(el, text)


def to_markdown(root: Tag) -> str:
    return DocsConverter(
        heading_style="ATX",
        bullets="-",
        escape_asterisks=False,
        escape_underscores=False,
        escape_misc=False,
    ).convert_soup(root)


HEADING_RE = re.compile(r"^#{1,6} ")
LIST_RE = re.compile(r"^\s*([-*+]|\d+\.)\s")
TABLE_RE = re.compile(r"^\s*\|")


def normalize_blocks(md: str) -> str:
    """Insert the blank lines GFM needs between adjacent block elements.

    The docs wrap a lot of block-level prose in inline `Text` spans, so
    markdownify emits paragraphs, lists and tables glued to their neighbours,
    which makes lists swallow the following sentence.
    """
    out: list[str] = []
    in_fence = False
    for line in md.split("\n"):
        if line.lstrip().startswith("```"):
            if not in_fence and out and out[-1].strip():
                out.append("")
            out.append(line)
            in_fence = not in_fence
            continue
        if in_fence:
            out.append(line)
            continue

        prev = out[-1] if out else ""
        prev_blank = not prev.strip()
        if not prev_blank:
            starts_block = (
                HEADING_RE.match(line)
                or (TABLE_RE.match(line) and not TABLE_RE.match(prev))
                or (LIST_RE.match(line) and not LIST_RE.match(prev) and not prev.startswith(("\t", "    ")))
            )
            ends_block = (
                line.strip()
                and not LIST_RE.match(line)
                and not line.startswith(("\t", "    ", ">"))
                and (LIST_RE.match(prev) or prev.startswith(("\t", "    ")))
            )
            leaves_table = line.strip() and not TABLE_RE.match(line) and TABLE_RE.match(prev)
            if starts_block or ends_block or leaves_table:
                out.append("")
        out.append(line)
    return "\n".join(out)


def tidy(md: str) -> str:
    md = md.replace("\u00a0", " ").replace("\u200b", "")
    md = re.sub(r"[ \t]+$", "", md, flags=re.MULTILINE)
    # Site furniture that survives as plain text.
    md = re.sub(r"^\s*(Updated on .*|Latest Dynatrace|Reference|Related tags|Dynatrace Platform)\s*$", "", md, flags=re.MULTILINE)
    md = re.sub(r"^\s*(Was this page helpful\?|Yes|No|On this page)\s*$", "", md, flags=re.MULTILINE)
    md = normalize_blocks(md)
    # Pill tags in the semantic dictionary sit flush against the sentence before
    # them ("...immutable.Tags: permission").
    md = re.sub(r"(?<=[.\w])(Tags:)", r" \1", md)
    md = re.sub(r"(?<=\S)[ \t]{2,}(?=\S)", " ", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def extract(html: str, url: str) -> tuple[str, str]:
    soup = BeautifulSoup(html, "lxml")
    root = soup.select_one('[data-testid="content-layout"]') or soup.select_one(
        '[data-testid="post-layout"]'
    )
    if root is None:
        raise RuntimeError(f"no content container found for {url}")

    title_el = root.select_one('[data-testid="content-layout:heading"]') or root.find("h1")
    title = title_el.get_text(strip=True) if title_el else url.rsplit("/", 1)[-1]

    inline_icon_images(root)
    bracket_tags(root)
    drop_figures(root)
    strip_chrome(root)
    rebuild_code_snippets(soup)
    flatten_callouts(soup)
    flatten_expands(soup)
    absolutize(soup)

    body = tidy(to_markdown(root))
    front = f"---\ntitle: {title}\nurl: {url}\nslug: {slug_for(url)}\n---\n\n"
    return title, front + body


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refetch", action="store_true", help="ignore the raw HTML cache")
    parser.add_argument("--only", nargs="*", default=None, help="substring filters on the URL")
    args = parser.parse_args()

    RAW_DIR.mkdir(exist_ok=True)
    PAGES_DIR.mkdir(exist_ok=True)

    urls = read_urls()
    if args.only:
        urls = [u for u in urls if any(f in u for f in args.only)]
        if not urls:
            print("no URLs matched the filter", file=sys.stderr)
            return 1

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "en-US,en;q=0.9"})

    failures = []
    for i, url in enumerate(urls, 1):
        slug = slug_for(url)
        try:
            html = fetch(url, session, args.refetch)
            title, md = extract(html, url)
            out = PAGES_DIR / f"{slug}.md"
            out.write_text(md, encoding="utf-8")
            print(f"[{i:2d}/{len(urls)}] {len(md):7d} chars  {title}")
        except Exception as exc:  # noqa: BLE001 - report and continue
            failures.append((url, exc))
            print(f"[{i:2d}/{len(urls)}] FAILED {url}: {exc}", file=sys.stderr)

    if failures:
        print(f"\n{len(failures)} page(s) failed:", file=sys.stderr)
        for url, exc in failures:
            print(f"  {url}: {exc}", file=sys.stderr)
        return 1
    print(f"\nOK: {len(urls)} pages -> {PAGES_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
