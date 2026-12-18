#!/usr/bin/env python3
"""Build downloadable PDF and EPUB editions of the Enterprise ALM for Power Platform.

The documentation site already renders every chapter to semantic HTML. This
module reuses that HTML so the ebook editions stay in step with the web
book: reading order comes from the MkDocs navigation, code blocks, tables,
callouts, implementation sections, comparison sections, links and SVG diagrams are preserved, and both editions carry the
notebook styling. The PDF is a fixed-layout A4 book built with ReportLab; the
EPUB 3 edition uses reflowable CSS and a generated JPEG cover for e-readers.
"""

from __future__ import annotations

import html
import io
import mimetypes
import re
import textwrap
import uuid
import zipfile
from datetime import date
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup, NavigableString, Tag
from reportlab.graphics import renderPDF
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Flowable,
    Frame,
    HRFlowable,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents
from svglib.svglib import svg2rlg

PDF_FILENAME = "enterprise-alm-for-power-platform.pdf"
EPUB_FILENAME = "enterprise-alm-for-power-platform.epub"

INK = colors.HexColor("#1c2f54")
INK_SOFT = colors.HexColor("#364563")
RED = colors.HexColor("#c8493c")
RED_DEEP = colors.HexColor("#a63a2f")
YELLOW = colors.HexColor("#f0d95a")
YELLOW_SOFT = colors.HexColor("#fff3b8")
PAPER = colors.HexColor("#fbf8ea")
PAPER_DEEP = colors.HexColor("#eee7d3")
NOTE = colors.HexColor("#fffdf4")
CODE_BG = colors.HexColor("#f4eedc")
MUTED = colors.HexColor("#5f6776")
BORDER = colors.HexColor("#d2c8ac")

INK_HEX = "#1c2f54"
INK_SOFT_HEX = "#364563"
RED_HEX = "#c8493c"
RED_DEEP_HEX = "#a63a2f"
YELLOW_HEX = "#f0d95a"
YELLOW_SOFT_HEX = "#fff3b8"
PAPER_HEX = "#fbf8ea"
PAPER_DEEP_HEX = "#eee7d3"
NOTE_HEX = "#fffdf4"
CODE_BG_HEX = "#f4eedc"
MUTED_HEX = "#5f6776"

A4_WIDTH, A4_HEIGHT = A4
MARGIN_LEFT = 22 * mm
MARGIN_RIGHT = 22 * mm
MARGIN_TOP = 25 * mm
MARGIN_BOTTOM = 22 * mm
FRAME_WIDTH = A4_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
FRAME_HEIGHT = A4_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM

BOOK_TITLE = "Enterprise ALM for Power Platform"
BOOK_SUBTITLE = "Using ALM4Dataverse"
BOOK_AUTHOR = "Rob Wood"
BOOK_YEAR = "2026"
BOOK_EDITION = "Preview edition 1.0"
BOOK_URL = "https://alm4dataverse.github.io/enterprise-alm-for-power-platform/"
NEUTRALITY_LINK = "https://alm4dataverse.github.io/"

PDF_STYLES: dict[str, ParagraphStyle] = {}
FONT_BODY = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_ITALIC = "Helvetica-Oblique"
FONT_MONO = "Courier"
FONT_MONO_BOLD = "Courier-Bold"


def _hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def _safe_text(value: str) -> str:
    replacements = {
        "→": "->",
        "←": "<-",
        "↔": "<->",
        "✓": "yes",
        "✔": "yes",
        "✗": "no",
        "✘": "no",
        "☐": "[ ]",
        "☑": "[x]",
        "≤": "<=",
        "≥": ">=",
        "≠": "!=",
        "≈": "~",
        "∞": "infinity",
        "\u00a0": " ",
        "\u200b": "",
        "\u200c": "",
        "\u200d": "",
        "\ufeff": "",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def _clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", _safe_text(value)).strip()


def _setup_styles() -> None:
    if PDF_STYLES:
        return

    body = ParagraphStyle(
        "EnterpriseAlmBody",
        fontName=FONT_BODY,
        fontSize=9.9,
        leading=15.2,
        textColor=INK_SOFT,
        spaceAfter=6.5,
        alignment=TA_LEFT,
        allowWidows=0,
        allowOrphans=0,
    )
    lead = ParagraphStyle(
        "EnterpriseAlmLead",
        parent=body,
        fontSize=11.2,
        leading=17.0,
        textColor=INK_SOFT,
        spaceAfter=10,
    )
    caption = ParagraphStyle(
        "EnterpriseAlmCaption",
        parent=body,
        fontName=FONT_ITALIC,
        fontSize=8.2,
        leading=11.4,
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceBefore=3,
        spaceAfter=10,
    )
    h1 = ParagraphStyle(
        "EnterpriseAlmH1",
        fontName=FONT_BOLD,
        fontSize=23.5,
        leading=27.5,
        textColor=INK,
        spaceBefore=0,
        spaceAfter=13,
        keepWithNext=1,
    )
    h2 = ParagraphStyle(
        "EnterpriseAlmH2",
        fontName=FONT_BOLD,
        fontSize=14.2,
        leading=18,
        textColor=INK,
        spaceBefore=14,
        spaceAfter=5,
        keepWithNext=1,
    )
    h3 = ParagraphStyle(
        "EnterpriseAlmH3",
        fontName=FONT_BOLD,
        fontSize=11.1,
        leading=14.5,
        textColor=INK,
        spaceBefore=10,
        spaceAfter=3,
        keepWithNext=1,
    )
    h4 = ParagraphStyle(
        "EnterpriseAlmH4",
        parent=h3,
        fontName=FONT_BOLD,
        fontSize=10.2,
        leading=13.5,
        textColor=INK_SOFT,
    )
    bullet = ParagraphStyle(
        "EnterpriseAlmBullet",
        parent=body,
        leftIndent=15,
        firstLineIndent=0,
        bulletIndent=3,
        spaceAfter=3.5,
    )
    quote = ParagraphStyle(
        "EnterpriseAlmQuote",
        parent=body,
        fontName=FONT_ITALIC,
        textColor=INK_SOFT,
        spaceAfter=4,
    )
    callout_title = ParagraphStyle(
        "EnterpriseAlmCalloutTitle",
        fontName=FONT_MONO_BOLD,
        fontSize=7.4,
        leading=9.5,
        textColor=RED_DEEP,
        spaceAfter=4,
    )
    callout_body = ParagraphStyle(
        "EnterpriseAlmCalloutBody",
        parent=body,
        fontSize=9.2,
        leading=14,
        textColor=INK_SOFT,
        spaceAfter=3,
    )
    callout_bullet = ParagraphStyle(
        "EnterpriseAlmCalloutBullet",
        parent=callout_body,
        leftIndent=12,
        bulletIndent=1,
        spaceAfter=2,
    )
    table_cell = ParagraphStyle(
        "EnterpriseAlmTableCell",
        parent=body,
        fontSize=7.35,
        leading=9.6,
        textColor=INK_SOFT,
        spaceAfter=0,
    )
    table_head = ParagraphStyle(
        "EnterpriseAlmTableHead",
        parent=table_cell,
        fontName=FONT_BOLD,
        fontSize=7.2,
        leading=9.4,
        textColor=PAPER,
    )
    toc_chapter = ParagraphStyle(
        "EnterpriseAlmTocChapter",
        fontName=FONT_BODY,
        fontSize=9.5,
        leading=14.2,
        textColor=INK,
        leftIndent=0,
        rightIndent=0,
        firstLineIndent=0,
        spaceBefore=1.5,
    )
    toc_section = ParagraphStyle(
        "EnterpriseAlmTocSection",
        parent=toc_chapter,
        fontSize=8.4,
        leading=12.2,
        leftIndent=12,
        textColor=INK_SOFT,
    )
    front_title = ParagraphStyle(
        "EnterpriseAlmFrontTitle",
        fontName=FONT_BOLD,
        fontSize=27,
        leading=32,
        textColor=INK,
        spaceAfter=8,
    )
    front_kicker = ParagraphStyle(
        "EnterpriseAlmFrontKicker",
        fontName=FONT_MONO_BOLD,
        fontSize=8,
        leading=11,
        textColor=RED_DEEP,
        spaceAfter=9,
    )
    contents_title = ParagraphStyle(
        "EnterpriseAlmContentsTitle",
        parent=h1,
        fontSize=22,
        spaceBefore=0,
    )
    footnote_title = ParagraphStyle(
        "EnterpriseAlmFootnoteTitle",
        parent=callout_title,
        fontSize=6.8,
        leading=9,
        textColor=MUTED,
        spaceAfter=3,
    )
    footnote_body = ParagraphStyle(
        "EnterpriseAlmFootnoteBody",
        parent=callout_body,
        fontSize=8.7,
        leading=13.0,
        spaceAfter=3,
    )
    footnote_bullet = ParagraphStyle(
        "EnterpriseAlmFootnoteBullet",
        parent=callout_bullet,
        fontSize=8.7,
        leading=13.0,
        spaceAfter=2,
    )
    tab_title = ParagraphStyle(
        "EnterpriseAlmTabTitle",
        fontName=FONT_MONO_BOLD,
        fontSize=8.2,
        leading=11,
        textColor=RED_DEEP,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=1,
    )

    PDF_STYLES.update(
        {
            "body": body,
            "lead": lead,
            "caption": caption,
            "h1": h1,
            "h2": h2,
            "h3": h3,
            "h4": h4,
            "bullet": bullet,
            "quote": quote,
            "callout_title": callout_title,
            "callout_body": callout_body,
            "callout_bullet": callout_bullet,
            "table_cell": table_cell,
            "table_head": table_head,
            "toc_chapter": toc_chapter,
            "toc_section": toc_section,
            "front_title": front_title,
            "front_kicker": front_kicker,
            "contents_title": contents_title,
            "footnote_title": footnote_title,
            "footnote_body": footnote_body,
            "footnote_bullet": footnote_bullet,
            "tab_title": tab_title,
        }
    )


def _flatten_nav(nav: Any) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []

    def visit(items: Any) -> None:
        if isinstance(items, dict):
            for label, value in items.items():
                if isinstance(value, str):
                    entries.append((str(label), value))
                else:
                    visit(value)
        elif isinstance(items, list):
            for item in items:
                visit(item)

    visit(nav)
    return entries


def _built_html_path(output_dir: Path, markdown_rel: str) -> Path:
    rel = Path(markdown_rel)
    if rel.name == "index.md":
        return output_dir / "index.html"
    if rel.name == "README.md":
        return output_dir / rel.parent / "index.html"
    return output_dir / rel.with_suffix("") / "index.html"


def _site_page_url(site_url: str, built_rel: Path) -> str:
    rel = built_rel.as_posix()
    if rel.endswith("/index.html"):
        rel = rel[: -len("index.html")]
    elif rel == "index.html":
        rel = ""
    return site_url.rstrip("/") + "/" + rel


class _Chapter:
    def __init__(
        self,
        index: int,
        label: str,
        markdown_rel: str,
        html_path: Path,
        built_rel: Path,
        site_url: str,
    ) -> None:
        self.index = index
        self.label = label
        self.markdown_rel = markdown_rel
        self.html_path = html_path
        self.built_rel = built_rel
        self.site_url = site_url
        self.soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
        article = self.soup.select_one("article.md-content__inner") or self.soup.select_one("article")
        if article is None:
            raise RuntimeError(f"Could not find chapter article in {html_path}")
        self.article = article
        for unwanted in self.article.select("a.headerlink, .md-source-file, script, style"):
            unwanted.decompose()
        h1 = self.article.find("h1")
        self.title = _clean_text(h1.get_text(" ", strip=True)) if h1 else label
        self.slug = f"chapter-{index:03d}"

    @property
    def page_url(self) -> str:
        return self.site_url

    @property
    def chapter_file(self) -> str:
        return f"text/chapter-{self.index:03d}.xhtml"


def _load_chapters(
    output_dir: Path, nav: list[Any], site_url: str
) -> list[_Chapter]:
    chapters: list[_Chapter] = []
    seen: set[str] = set()
    for label, markdown_rel in _flatten_nav(nav):
        if not markdown_rel or not markdown_rel.endswith(".md"):
            continue
        if markdown_rel == "index.md" or markdown_rel in seen:
            continue
        seen.add(markdown_rel)
        html_path = _built_html_path(output_dir, markdown_rel)
        if not html_path.exists():
            raise RuntimeError(f"Ebook chapter HTML not found: {html_path}")
        built_rel = html_path.relative_to(output_dir)
        page_url = _site_page_url(site_url, built_rel)
        chapters.append(
            _Chapter(len(chapters) + 1, label, markdown_rel, html_path, built_rel, page_url)
        )
    if not chapters:
        raise RuntimeError("No chapters found for Enterprise ALM for Power Platform ebook")
    return chapters


# ---------------------------------------------------------------------------
# Shared helpers for HTML to ReportLab / EPUB
# ---------------------------------------------------------------------------


def _is_external_href(href: str) -> bool:
    parsed = urlparse(href)
    return bool(parsed.scheme or href.startswith("//") or href.startswith("mailto:") or href.startswith("tel:"))


def _resolve_link(href: str, chapter: _Chapter) -> str:
    href = (href or "").strip()
    if not href:
        return ""
    if href.startswith("#"):
        return chapter.page_url + href
    if _is_external_href(href):
        return href
    return urljoin(chapter.page_url, href)


def _resolve_asset(src: str, chapter: _Chapter, output_dir: Path) -> Path | None:
    src = (src or "").strip()
    if not src:
        return None
    if src.startswith("data:"):
        return None
    if _is_external_href(src):
        return None
    candidate = (chapter.html_path.parent / src).resolve()
    try:
        candidate.relative_to(output_dir.resolve())
        return candidate if candidate.exists() else None
    except ValueError:
        return None


def _inline_markup(
    node: Any,
    chapter: _Chapter,
    *,
    code_size: str | None = None,
    link_all: bool = True,
) -> str:
    if isinstance(node, NavigableString):
        if isinstance(node, Tag) and node.name in {"script", "style"}:
            return ""
        return html.escape(re.sub(r"\s+", " ", _safe_text(str(node))), quote=False)

    if not isinstance(node, Tag):
        return ""

    name = node.name.lower()
    if name in {"script", "style"}:
        return ""
    if name == "br":
        return "<br/>"
    if name == "img":
        return html.escape(_clean_text(node.get("alt", "")), quote=False)

    inner = "".join(
        _inline_markup(child, chapter, code_size=code_size, link_all=link_all)
        for child in node.children
    )
    if not inner:
        return ""

    if name in {"strong", "b"}:
        return f"<b>{inner}</b>"
    if name in {"em", "i"}:
        return f"<i>{inner}</i>"
    if name in {"code", "kbd", "samp"}:
        size_attr = f' size="{code_size}"' if code_size else ""
        return f'<font name="{FONT_MONO}"{size_attr} color="#7a2e25">{inner}</font>'
    if name in {"sup"}:
        return f"<super>{inner}</super>"
    if name in {"sub"}:
        return f"<sub>{inner}</sub>"
    if name in {"u"}:
        return f"<u>{inner}</u>"
    if name == "mark":
        return f"<b>{inner}</b>"
    if name == "a":
        href = _resolve_link(str(node.get("href", "")), chapter)
        if href and link_all:
            return f'<a href="{html.escape(href, quote=True)}">{inner}</a>'
        return inner
    if name in {"span", "small", "abbr", "cite", "q", "s", "del", "ins", "label"}:
        return inner
    if name in {"p", "div"}:
        return inner + " " if inner else ""
    return inner


def _inline_text(node: Any) -> str:
    return _clean_text(node.get_text(" ", strip=True))


def _paragraph_text(markup: str) -> str:
    cleaned = re.sub(r"^(\s|&nbsp;)+", "", markup)
    cleaned = re.sub(r"(\s|&nbsp;)+$", "", cleaned)
    return cleaned


# ---------------------------------------------------------------------------
# ReportLab flowables
# ---------------------------------------------------------------------------


class CodeBlock(Flowable):
    def __init__(
        self,
        text: str,
        width: float,
        *,
        font_name: str = FONT_MONO,
        font_size: float = 7.2,
        leading: float = 9.3,
    ) -> None:
        super().__init__()
        self.width = width
        self.font_name = font_name
        self.font_size = font_size
        self.leading = leading
        self.padding = 7
        self.inner_width = max(20, width - (self.padding * 2) - 5)
        char_width = self.font_size * 0.6
        max_chars = max(30, int(self.inner_width / char_width))
        raw_lines = _safe_text(text).replace("\t", "    ").replace("\r\n", "\n").replace("\r", "\n").split("\n")
        while raw_lines and not raw_lines[0].strip():
            raw_lines.pop(0)
        while raw_lines and not raw_lines[-1].strip():
            raw_lines.pop()
        lines: list[str] = []
        for raw in raw_lines:
            if len(raw) <= max_chars:
                lines.append(raw.rstrip())
                continue
            wrapped = textwrap.wrap(
                raw,
                width=max_chars,
                replace_whitespace=False,
                drop_whitespace=False,
                break_long_words=True,
                break_on_hyphens=False,
            ) or [""]
            lines.append(wrapped[0].rstrip())
            for continuation in wrapped[1:]:
                lines.append("    " + continuation.rstrip())
        if not lines:
            lines = [""]
        self.lines = lines

    def wrap(self, avail_width: float, avail_height: float) -> tuple[float, float]:
        self.width = min(self.width, avail_width)
        self.height = self.padding * 2 + len(self.lines) * self.leading + 2
        return self.width, self.height

    def split(self, avail_width: float, avail_height: float) -> list[Flowable]:
        self.wrap(avail_width, avail_height)
        max_lines = max(1, int((avail_height - self.padding * 2 - 2) / self.leading))
        if len(self.lines) <= max_lines or max_lines < 3:
            return []
        first = CodeBlock("\n".join(self.lines[:max_lines]), avail_width)
        first.lines = self.lines[:max_lines]
        rest = CodeBlock("\n".join(self.lines[max_lines:]), avail_width)
        rest.lines = self.lines[max_lines:]
        return [first, rest]

    def draw(self) -> None:
        c = self.canv
        c.saveState()
        c.setFillColor(CODE_BG)
        c.setStrokeColor(colors.HexColor("#d7cdb2"))
        c.setLineWidth(0.45)
        c.roundRect(0, 0, self.width, self.height, 2, fill=1, stroke=1)
        c.setFillColor(RED)
        c.rect(0, 0, 2.4, self.height, fill=1, stroke=0)
        c.setFont(self.font_name, self.font_size)
        c.setFillColor(INK)
        y = self.height - self.padding - self.font_size + 1
        for line in self.lines:
            c.drawString(self.padding + 4, y, line)
            y -= self.leading
        c.restoreState()


class CalloutBox(Flowable):
    """A simple single-cell box wrapper used for callouts and quotes."""

    def __init__(
        self,
        content: list[Flowable],
        width: float,
        *,
        background: colors.Color = NOTE,
        border: colors.Color = RED_DEEP,
        title: str | None = None,
        title_color: colors.Color = RED_DEEP,
    ) -> None:
        super().__init__()
        self.content = content
        self.width = width
        self.background = background
        self.border = border
        self.title = title
        self.title_color = title_color

    def _table(self) -> Table:
        row: list[Any] = []
        if self.title:
            title_style = ParagraphStyle(
                "InlineCalloutTitle",
                parent=PDF_STYLES["callout_title"],
                textColor=self.title_color,
            )
            row = [Paragraph(html.escape(self.title.upper()), title_style), Spacer(1, 2)]
        row.extend(self.content)
        if not row:
            row = [Spacer(1, 1)]
        data: list[list[Any]] = [[row]]
        table = Table(data, colWidths=[self.width], hAlign="LEFT", splitByRow=1)
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), self.background),
                    ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
                    ("LINEBEFORE", (0, 0), (0, -1), 3.2, self.border),
                    ("LEFTPADDING", (0, 0), (-1, -1), 9),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        return table

    def wrap(self, avail_width: float, avail_height: float) -> tuple[float, float]:
        self.width = min(self.width, avail_width)
        self._table_obj = self._table()
        w, h = self._table_obj.wrap(self.width, avail_height)
        self.width, self.height = w, h
        return w, h

    def split(self, avail_width: float, avail_height: float) -> list[Flowable]:
        self.wrap(avail_width, avail_height)
        if self.height <= avail_height:
            return []
        return self._table_obj.split(self.width, avail_height)

    def draw(self) -> None:
        self._table_obj.drawOn(self.canv, 0, 0)


class FrontMatterFlowable(Flowable):
    """Paints the notebook cover on page one."""

    def __init__(self, logo_path: Path | None) -> None:
        super().__init__()
        self.logo_path = logo_path
        self.width = A4_WIDTH
        self.height = A4_HEIGHT

    def wrap(self, avail_width: float, avail_height: float) -> tuple[float, float]:
        return 0, 0

    def draw(self) -> None:
        c = self.canv
        _draw_cover(c, self.logo_path, A4_WIDTH, A4_HEIGHT)


def _draw_cover(
    c: pdfcanvas.Canvas,
    logo_path: Path | None,
    width: float,
    height: float,
    stats_text: str = "77 chapters · 25+ diagrams",
) -> None:
    c.saveState()
    c.setFillColor(PAPER)
    c.rect(0, 0, width, height, fill=1, stroke=0)
    # Subtle field-notebook grid
    c.saveState()
    c.setStrokeColor(colors.Color(0.31, 0.44, 0.61, alpha=0.08))
    c.setLineWidth(0.45)
    step = 22
    x = 0.0
    while x <= width:
        c.line(x, 0, x, height)
        x += step
    y = 0.0
    while y <= height:
        c.line(0, y, width, y)
        y += step
    c.restoreState()

    # Red margin rule and punched holes
    margin_x = 58 * mm
    c.setStrokeColor(RED)
    c.setLineWidth(1.2)
    c.line(margin_x - 28, 35, margin_x - 28, height - 45)
    c.setFillColor(PAPER_DEEP)
    c.setStrokeColor(colors.HexColor("#b9b098"))
    c.setLineWidth(0.8)
    for hole_y in (140, 280, 420, 560, 700):
        c.circle(margin_x - 43, hole_y, 7, fill=1, stroke=1)

    # Top labels
    c.setFillColor(INK)
    c.setFont(FONT_MONO_BOLD, 8.2)
    c.drawString(margin_x, height - 58, "ENTERPRISE ALM FOR POWER PLATFORM")
    c.setFont(FONT_MONO, 8.2)
    c.setFillColor(MUTED)
    c.drawRightString(width - 42, height - 58, f"PREVIEW EDITION 1.0  ·  {BOOK_YEAR}")
    c.setStrokeColor(INK)
    c.setLineWidth(1.4)
    c.line(margin_x, height - 69, width - 42, height - 69)

    if logo_path and logo_path.exists():
        try:
            c.drawImage(
                str(logo_path),
                42,
                height - 112,
                width=56,
                height=56,
                mask="auto",
                preserveAspectRatio=True,
            )
        except Exception:
            pass

    # Sticky note
    c.saveState()
    c.translate(width - 155, height - 170)
    c.rotate(2.6)
    c.setFillColor(YELLOW)
    c.setStrokeColor(colors.HexColor("#cbb55a"))
    c.setLineWidth(0.8)
    c.rect(-82, -27, 188, 54, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#4d421a"))
    c.setFont(FONT_MONO_BOLD, 9)
    c.drawCentredString(12, 6, "Preview - We're working on it!")
    c.drawCentredString(12, -8, "Early public preview")
    c.restoreState()

    # Title with yellow highlighter bar
    title_y = height - 320
    c.setFillColor(YELLOW)
    c.setFillAlpha(0.92)
    c.rect(margin_x - 4, title_y - 9, width - margin_x - 90, 25, fill=1, stroke=0)
    c.setFillAlpha(1)
    c.setFillColor(INK)
    c.setFont(FONT_BOLD, 42)
    c.drawString(margin_x, title_y, "Enterprise ALM")
    c.setFont(FONT_BOLD, 34)
    c.drawString(margin_x, title_y - 60, "for Power Platform")
    c.setFillColor(INK_SOFT)
    c.setFont(FONT_BOLD, 16)
    subtitle_lines = [
        "Using ALM4Dataverse",
    ]
    sy = title_y - 108
    for line in subtitle_lines:
        c.drawString(margin_x, sy, line)
        sy -= 22
    c.setFont(FONT_BODY, 12.5)
    for line in (
        "A practical enterprise ALM reference for Power Apps,",
        "Dynamics 365 and Copilot apps built on Dataverse",
    ):
        c.drawString(margin_x, sy, line)
        sy -= 18

    c.setStrokeColor(YELLOW)
    c.setLineWidth(4)
    c.line(margin_x, sy - 4, margin_x + 168, sy - 4)
    c.setStrokeColor(RED)
    c.setLineWidth(1.6)
    c.line(margin_x, sy - 10, margin_x + 92, sy - 10)

    # Footer details
    c.setFillColor(INK)
    c.setFont(FONT_BOLD, 11.5)
    c.drawString(margin_x, 112, BOOK_AUTHOR)
    c.setFont(FONT_MONO, 8)
    c.setFillColor(MUTED)
    c.drawString(margin_x, 96, "ALM4Dataverse · Preview edition 1.0")
    c.drawString(margin_x, 82, "alm4dataverse.github.io/enterprise-alm-for-power-platform")
    c.drawRightString(width - 42, 96, stats_text)
    c.restoreState()


class _EbookBuilder(BaseDocTemplate):
    def __init__(
        self,
        filename: str,
        *,
        logo_path: Path | None,
        stats_text: str = "77 chapters · 25+ diagrams",
    ) -> None:
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=MARGIN_LEFT,
            rightMargin=MARGIN_RIGHT,
            topMargin=MARGIN_TOP,
            bottomMargin=MARGIN_BOTTOM,
            title=BOOK_TITLE,
            author=BOOK_AUTHOR,
            subject=BOOK_SUBTITLE,
            creator="ALM4Dataverse Enterprise ALM for Power Platform documentation build",
        )
        self.logo_path = logo_path
        self.stats_text = stats_text
        self._chapter_title = ""
        cover_frame = Frame(0, 0, A4_WIDTH, A4_HEIGHT, id="cover", showBoundary=0)
        front_frame = Frame(
            MARGIN_LEFT,
            MARGIN_BOTTOM,
            FRAME_WIDTH,
            FRAME_HEIGHT,
            id="front",
            showBoundary=0,
        )
        body_frame = Frame(
            MARGIN_LEFT,
            MARGIN_BOTTOM + 2,
            FRAME_WIDTH,
            FRAME_HEIGHT - 2,
            id="body",
            showBoundary=0,
        )
        self.addPageTemplates(
            [
                PageTemplate(id="cover", frames=[cover_frame], onPage=self._on_page),
                PageTemplate(id="front", frames=[front_frame], onPage=self._on_page),
                PageTemplate(id="body", frames=[body_frame], onPage=self._on_page),
            ]
        )

    def _on_page(self, canv: pdfcanvas.Canvas, doc: BaseDocTemplate) -> None:
        template = doc.pageTemplate.id
        if template == "cover":
            _draw_cover(canv, self.logo_path, A4_WIDTH, A4_HEIGHT, self.stats_text)
            return
        canv.saveState()
        canv.setFillColor(PAPER)
        canv.rect(0, 0, A4_WIDTH, A4_HEIGHT, fill=1, stroke=0)
        # Header
        top_y = A4_HEIGHT - 17 * mm
        canv.setFillColor(INK)
        canv.setFont(FONT_MONO_BOLD, 6.8)
        canv.drawString(MARGIN_LEFT, top_y, "ENTERPRISE ALM FOR POWER PLATFORM")
        canv.setFillColor(MUTED)
        canv.setFont(FONT_MONO, 6.8)
        canv.drawRightString(A4_WIDTH - MARGIN_RIGHT, top_y, "PREVIEW EDITION 1.0")
        canv.setStrokeColor(INK)
        canv.setLineWidth(0.65)
        canv.line(MARGIN_LEFT, top_y - 5, A4_WIDTH - MARGIN_RIGHT, top_y - 5)
        canv.setStrokeColor(YELLOW)
        canv.setLineWidth(2.2)
        canv.line(MARGIN_LEFT, top_y - 5, MARGIN_LEFT + 48, top_y - 5)
        # Footer
        foot_y = 13 * mm
        canv.setStrokeColor(BORDER)
        canv.setLineWidth(0.45)
        canv.line(MARGIN_LEFT, foot_y + 9, A4_WIDTH - MARGIN_RIGHT, foot_y + 9)
        canv.setFillColor(MUTED)
        canv.setFont(FONT_MONO, 6.7)
        canv.drawString(MARGIN_LEFT, foot_y, "Preview edition 1.0")
        canv.setFillColor(INK)
        canv.setFont(FONT_MONO_BOLD, 7.2)
        canv.drawRightString(A4_WIDTH - MARGIN_RIGHT, foot_y, f"Page {doc.page}")
        canv.restoreState()

    def afterFlowable(self, flowable: Flowable) -> None:
        bookmark = getattr(flowable, "_ebook_bookmark", None)
        if not bookmark:
            return
        title = getattr(flowable, "_ebook_title", "")
        level = int(getattr(flowable, "_ebook_level", 0))
        self.canv.bookmarkPage(bookmark)
        self.canv.addOutlineEntry(title, bookmark, level=level, closed=False)
        if level == 0:
            self.notify("TOCEntry", (0, title, self.page))


def _add_headings_flowables(
    story: list[Flowable],
    chapter: _Chapter,
    *,
    section_counter: list[int],
) -> tuple[Paragraph | None, Any]:
    article = chapter.article
    h1 = article.find("h1")
    if h1 is None:
        return None, None
    title = _clean_text(h1.get_text(" ", strip=True))
    p = Paragraph(html.escape(title), PDF_STYLES["h1"])
    p._ebook_bookmark = chapter.slug  # type: ignore[attr-defined]
    p._ebook_title = title  # type: ignore[attr-defined]
    p._ebook_level = 0  # type: ignore[attr-defined]
    return p, h1


def _html_blocks_to_flowables(
    container: Tag | Any,
    chapter: _Chapter,
    output_dir: Path,
    *,
    width: float = FRAME_WIDTH,
    context: str = "body",
    depth: int = 0,
) -> list[Flowable]:
    _setup_styles()
    flowables: list[Flowable] = []
    children = list(container.children) if isinstance(container, Tag) else [container]
    i = 0
    section_counter = 0
    while i < len(children):
        node = children[i]
        i += 1
        if isinstance(node, NavigableString):
            text = _clean_text(str(node))
            if text and context == "body":
                flowables.append(Paragraph(html.escape(text), PDF_STYLES["body"]))
            continue
        if not isinstance(node, Tag):
            continue
        name = node.name.lower()
        classes = node.get("class") or []

        if name in {"script", "style", "nav", "header", "footer", "form", "button"}:
            continue
        if name == "h1":
            continue
        if name in {"h2", "h3", "h4", "h5", "h6"}:
            level = int(name[1])
            markup = _paragraph_text(_inline_markup(node, chapter))
            if not markup:
                continue
            section_counter += 1
            style_key = {2: "h2", 3: "h3"}.get(level, "h4")
            p = Paragraph(markup, PDF_STYLES[style_key])
            p._ebook_bookmark = f"{chapter.slug}-s{section_counter}"  # type: ignore[attr-defined]
            p._ebook_title = _clean_text(node.get_text(" ", strip=True))  # type: ignore[attr-defined]
            p._ebook_level = 1 if level == 2 else 2  # type: ignore[attr-defined]
            if level == 2:
                flowables.append(p)
            else:
                flowables.append(p)
            continue
        if name == "p":
            imgs = node.find_all("img")
            non_img_text = _clean_text(node.get_text(" ", strip=True))
            if imgs and not non_img_text:
                # Look ahead for a caption paragraph and keep them together.
                caption_node = None
                caption_text = ""
                if i < len(children):
                    nxt = children[i]
                    if isinstance(nxt, Tag) and nxt.name == "p":
                        nxt_text = _clean_text(nxt.get_text(" ", strip=True))
                        if re.match(r"^Figure\s+\d+\.", nxt_text):
                            caption_node = nxt
                            caption_text = nxt_text
                for img in imgs:
                    img_flow = _make_image_flowable(img, chapter, output_dir, width)
                    if img_flow is None:
                        continue
                    group: list[Flowable] = [img_flow]
                    if caption_node is not None and caption_text:
                        mark = _paragraph_text(_inline_markup(caption_node, chapter))
                        cap = Paragraph(mark, PDF_STYLES["caption"])
                        group.extend([Spacer(1, 2), cap])
                    flowables.append(KeepTogether(group))
                    break
                if caption_node is not None:
                    i += 1
                continue
            if imgs:
                for img in imgs:
                    img_flow = _make_image_flowable(img, chapter, output_dir, width)
                    if img_flow is not None:
                        flowables.append(img_flow)
            markup = _paragraph_text(_inline_markup(node, chapter))
            if not markup:
                continue
            style_key = "body"
            if context == "callout":
                style_key = "callout_body"
            elif context == "footnote":
                style_key = "footnote_body"
            elif context == "quote":
                style_key = "quote"
            elif re.match(r"^Figure\s+\d+\.", _inline_text(node)):
                style_key = "caption"
            elif depth == 0 and i <= 2 and len(flowables) <= 1:
                style_key = "lead"
            flowables.append(Paragraph(markup, PDF_STYLES[style_key]))
            continue
        if name in {"ul", "ol"}:
            flowables.extend(
                _list_flowables(node, chapter, output_dir, width=width, context=context, depth=depth)
            )
            continue
        if name == "table":
            table_flow = _table_flowable(node, chapter, width)
            if table_flow is not None:
                flowables.append(table_flow)
                flowables.append(Spacer(1, 8))
            continue
        if name == "pre":
            code_text = node.get_text("", strip=False)
            code_text = "\n".join(line.rstrip() for line in code_text.splitlines())
            if code_text.strip():
                flowables.append(CodeBlock(code_text, width))
                flowables.append(Spacer(1, 8))
            continue
        if name == "blockquote":
            inner = _html_blocks_to_flowables(
                node, chapter, output_dir, width=width - 24, context="quote", depth=depth + 1
            )
            if inner:
                flowables.append(
                    CalloutBox(inner, width, background=colors.HexColor("#f7f2e2"), border=RED)
                )
                flowables.append(Spacer(1, 8))
            continue
        if name == "div" and "tabbed-set" in classes:
            label_nodes = node.select(".tabbed-labels > label")
            blocks = node.select(".tabbed-content > .tabbed-block")
            if not blocks:
                blocks = node.find_all("div", class_="tabbed-block")
            labels = [_clean_text(label.get_text(" ", strip=True)) for label in label_nodes]
            for idx, block in enumerate(blocks):
                if idx < len(labels) and labels[idx]:
                    flowables.append(CondPageBreak(85))
                    flowables.append(Paragraph(html.escape(labels[idx].upper()), PDF_STYLES["tab_title"]))
                inner = _html_blocks_to_flowables(
                    block, chapter, output_dir, width=width, context=context, depth=depth + 1
                )
                flowables.extend(inner)
                if idx < len(blocks) - 1:
                    flowables.append(
                        HRFlowable(
                            width="100%",
                            thickness=0.5,
                            color=YELLOW,
                            spaceBefore=5,
                            spaceAfter=5,
                        )
                    )
            flowables.append(Spacer(1, 4))
            continue
        if name in {"aside", "div"} and "enterprise-alm-footnote" in classes:
            copy_soup = BeautifulSoup(str(node), "html.parser")
            copy_node = copy_soup.find("aside") or copy_soup.find("div")
            title = "Footnote · ALM4Dataverse"
            if copy_node is not None:
                label_node = copy_node.find(class_="enterprise-alm-footnote__label")
                if label_node is not None:
                    label_title = _clean_text(label_node.get_text(" ", strip=True))
                    if label_title:
                        title = label_title
                    label_node.extract()
            inner_source = copy_node if copy_node is not None else copy_soup
            inner = _html_blocks_to_flowables(
                inner_source, chapter, output_dir, width=width, context="footnote", depth=depth + 1
            )
            if inner:
                flowables.append(CondPageBreak(95))
                flowables.append(Spacer(1, 5))
                flowables.append(
                    HRFlowable(
                        width="100%",
                        thickness=0.6,
                        color=colors.HexColor("#c9bfa3"),
                        spaceBefore=0,
                        spaceAfter=5,
                    )
                )
                flowables.append(
                    Paragraph(html.escape(title.upper()), PDF_STYLES["footnote_title"])
                )
                flowables.extend(inner)
                flowables.append(Spacer(1, 6))
            continue
        if name == "div" and "admonition" in classes:
            kind = next(
                (
                    c
                    for c in classes
                    if c in {"note", "tip", "warning", "important", "caution", "danger", "info"}
                ),
                "note",
            )
            title_node = node.find(class_="admonition-title")
            title = _clean_text(title_node.get_text(" ", strip=True)) if title_node else kind.title()
            if title_node is not None:
                title_node.extract()
            inner = _html_blocks_to_flowables(
                node, chapter, output_dir, width=width - 24, context="callout", depth=depth + 1
            )
            bg = NOTE
            border = RED_DEEP
            if kind == "tip":
                bg = colors.HexColor("#fffdf0")
                border = colors.HexColor("#c9ad32")
            elif kind in {"warning", "caution", "danger"}:
                bg = colors.HexColor("#fff6e8")
                border = RED
            elif kind in {"important"}:
                bg = colors.HexColor("#fff9ed")
                border = INK
            if inner:
                flowables.append(CalloutBox(inner, width, background=bg, border=border, title=title))
                flowables.append(Spacer(1, 8))
            continue
        if name == "details":
            summary = node.find("summary")
            if summary is not None:
                summary_text = _clean_text(summary.get_text(" ", strip=True))
                summary.extract()
                if summary_text:
                    flowables.append(Paragraph(f"<b>{html.escape(summary_text)}</b>", PDF_STYLES["h3"]))
            inner = _html_blocks_to_flowables(node, chapter, output_dir, width=width, depth=depth + 1)
            flowables.extend(inner)
            continue
        if name == "img":
            img_flow = _make_image_flowable(node, chapter, output_dir, width)
            if img_flow is not None:
                flowables.append(img_flow)
            continue
        if name == "hr":
            flowables.append(HRFlowable(width="100%", thickness=0.7, color=YELLOW, spaceBefore=5, spaceAfter=8))
            continue
        if name in {"figure"}:
            imgs = node.find_all("img")
            for img in imgs:
                img_flow = _make_image_flowable(img, chapter, output_dir, width)
                if img_flow is not None:
                    flowables.append(img_flow)
            cap = node.find("figcaption")
            if cap is not None:
                cap_markup = _paragraph_text(_inline_markup(cap, chapter))
                if cap_markup:
                    flowables.append(Paragraph(cap_markup, PDF_STYLES["caption"]))
            else:
                inner = _html_blocks_to_flowables(node, chapter, output_dir, width=width, depth=depth + 1)
                flowables.extend(inner)
            continue
        # Generic containers (e.g. wrapper divs) recurse into their children.
        if name in {"div", "section", "article", "main", "aside", "header"}:
            inner = _html_blocks_to_flowables(node, chapter, output_dir, width=width, context=context, depth=depth)
            flowables.extend(inner)
            continue
        # Inline tags at block level: wrap in a paragraph.
        markup = _paragraph_text(_inline_markup(node, chapter))
        if markup:
            style_key = "callout_body" if context == "callout" else ("footnote_body" if context == "footnote" else "body")
            flowables.append(Paragraph(markup, PDF_STYLES[style_key]))

    return flowables


def _list_flowables(
    list_node: Tag,
    chapter: _Chapter,
    output_dir: Path,
    *,
    width: float,
    context: str = "body",
    depth: int = 0,
) -> list[Flowable]:
    flowables: list[Flowable] = []
    ordered = list_node.name.lower() == "ol"
    number = 1
    for li in list_node.find_all("li", recursive=False):
        nested_lists: list[Tag] = []
        for child in list(li.children):
            if isinstance(child, Tag) and child.name in {"ul", "ol"}:
                nested_lists.append(child)
                child.extract()
        checkbox = li.find("input", attrs={"type": "checkbox"})
        prefix = ""
        if checkbox is not None:
            prefix = "[x] " if checkbox.has_attr("checked") else "[ ] "
        unordered_bullet = "•" if depth == 0 else "–"
        bullet_text = f"{number}." if ordered else unordered_bullet
        if prefix:
            bullet_text = prefix.strip() + " " + bullet_text
        markup = _paragraph_text(_inline_markup(li, chapter))
        if markup:
            if context == "callout":
                style = ParagraphStyle(
                    f"CalloutBullet{context}{depth}",
                    parent=PDF_STYLES["callout_bullet"],
                    leftIndent=12 + depth * 10,
                    bulletIndent=1 + depth * 10,
                )
            elif context == "footnote":
                style = ParagraphStyle(
                    f"FootnoteBullet{depth}",
                    parent=PDF_STYLES["footnote_bullet"],
                    leftIndent=15 + depth * 12,
                    bulletIndent=3 + depth * 12,
                )
            else:
                style = ParagraphStyle(
                    f"EnterpriseAlmBullet{depth}",
                    parent=PDF_STYLES["bullet"],
                    leftIndent=15 + depth * 12,
                    bulletIndent=3 + depth * 12,
                )
            flowables.append(Paragraph(markup, style, bulletText=bullet_text))
        for nested in nested_lists:
            flowables.extend(
                _list_flowables(
                    nested,
                    chapter,
                    output_dir,
                    width=width - 20,
                    context=context,
                    depth=depth + 1,
                )
            )
        number += 1
    if flowables:
        flowables.append(Spacer(1, 4))
    return flowables


def _table_flowable(table_node: Tag, chapter: _Chapter, width: float) -> Table | None:
    rows: list[list[Any]] = []
    header_rows = 0
    thead = table_node.find("thead")
    if thead:
        for tr in thead.find_all("tr"):
            cells = tr.find_all(["th", "td"], recursive=False)
            if cells:
                rows.append(cells)
                header_rows += 1
    body = table_node.find("tbody") or table_node
    for tr in body.find_all("tr", recursive=False):
        cells = tr.find_all(["th", "td"], recursive=False)
        if cells:
            rows.append(cells)
    if not rows:
        return None
    ncols = max(len(r) for r in rows)
    if ncols == 0:
        return None

    def cell_markup(cell: Tag) -> str:
        parts: list[str] = []
        for child in cell.children:
            if isinstance(child, NavigableString):
                text = re.sub(r"\s+", " ", _safe_text(str(child))).strip()
                if text:
                    parts.append(html.escape(text, quote=False))
            elif isinstance(child, Tag):
                if child.name in {"ul", "ol"}:
                    items = []
                    for li in child.find_all("li", recursive=False):
                        items.append("• " + _paragraph_text(_inline_markup(li, chapter)))
                    if items:
                        parts.append("<br/>".join(items))
                elif child.name == "p":
                    parts.append(_paragraph_text(_inline_markup(child, chapter)))
                else:
                    parts.append(_paragraph_text(_inline_markup(child, chapter)))
        return _paragraph_text(" ".join(p for p in parts if p))

    text_matrix: list[list[str]] = []
    for r in rows:
        vals: list[str] = []
        for idx in range(ncols):
            if idx < len(r):
                vals.append(cell_markup(r[idx]))
            else:
                vals.append("")
        text_matrix.append(vals)
    if not any(any(v.strip() for v in row) for row in text_matrix):
        return None

    # Weight columns by content length with sensible bounds.
    weights = []
    for col in range(ncols):
        lengths = [
            len(re.sub(r"<[^>]+>", "", row[col]))
            for row in text_matrix
            if col < len(row)
        ]
        avg = sum(lengths) / max(1, len(lengths))
        weights.append(max(7.0, min(42.0, avg ** 0.82)))
    total = sum(weights) or 1
    min_col = min(38.0, width / ncols)
    col_widths = [max(min_col, width * w / total) for w in weights]
    scale = width / sum(col_widths)
    col_widths = [w * scale for w in col_widths]

    table_data: list[list[Paragraph]] = []
    for r_idx, row in enumerate(text_matrix):
        row_paras: list[Paragraph] = []
        for c_idx, val in enumerate(row):
            is_head = r_idx < header_rows or (r_idx == 0 and all(c.name == "th" for c in rows[0]))
            style = PDF_STYLES["table_head"] if is_head else PDF_STYLES["table_cell"]
            row_paras.append(Paragraph(val or " ", style))
        table_data.append(row_paras)

    repeat = max(1, header_rows) if header_rows else 1
    table = Table(table_data, colWidths=col_widths, repeatRows=repeat, hAlign="LEFT", splitByRow=1)
    style_cmds: list[Any] = [
        ("BACKGROUND", (0, 0), (-1, repeat - 1), INK),
        ("TEXTCOLOR", (0, 0), (-1, repeat - 1), PAPER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, BORDER),
        ("BOX", (0, 0), (-1, -1), 0.55, colors.HexColor("#b8ae93")),
    ]
    if repeat < len(table_data):
        style_cmds.append(("ROWBACKGROUNDS", (0, repeat), (-1, -1), [PAPER, colors.HexColor("#f6f1e2")]))
    table.setStyle(TableStyle(style_cmds))
    return table


def _make_image_flowable(
    img_node: Tag,
    chapter: _Chapter,
    output_dir: Path,
    width: float,
    *,
    max_height: float = 560,
) -> Flowable | None:
    src = str(img_node.get("src", ""))
    alt = _clean_text(str(img_node.get("alt", "")))
    asset = _resolve_asset(src, chapter, output_dir)
    if asset is None:
        return Paragraph(html.escape(f"[Image unavailable: {alt or src}]"), PDF_STYLES["caption"])
    try:
        if asset.suffix.lower() == ".svg":
            drawing = svg2rlg(str(asset))
            if drawing is None or not drawing.width or not drawing.height:
                raise ValueError("empty SVG drawing")
            scale = min(width / drawing.width, max_height / drawing.height)
            drawing.scale(scale, scale)
            drawing.width *= scale
            drawing.height *= scale
            drawing.hAlign = "CENTER"
            return drawing
        from PIL import Image as PILImage

        with PILImage.open(asset) as pil_img:
            iw, ih = pil_img.size
        scale = min(width / iw, max_height / ih)
        w, h = iw * scale, ih * scale
        report_image = Image(str(asset), width=w, height=h)
        report_image.hAlign = "CENTER"
        return report_image
    except Exception as exc:  # Keep building with a clear placeholder
        return Paragraph(
            html.escape(f"[Diagram could not be rendered: {asset.name} ({exc})]"),
            PDF_STYLES["caption"],
        )


# ---------------------------------------------------------------------------
# PDF assembly
# ---------------------------------------------------------------------------


def _front_matter_story() -> list[Flowable]:
    _setup_styles()
    flowables: list[Flowable] = []
    flowables.append(Spacer(1, 8))
    flowables.append(Paragraph("ABOUT THIS BOOK", PDF_STYLES["front_kicker"]))
    flowables.append(Paragraph("Enterprise ALM for Power Platform: Using ALM4Dataverse", PDF_STYLES["front_title"]))
    flowables.append(
        Paragraph(
            "Getting Power Platform, Dynamics 365 and Copilot apps on Dataverse through the whole lifecycle without losing your grip "
            "on what went where. This practical, opinionated reference covers environments and solutions, source control, builds, deployment "
            "settings and identities, configuration data and assets, testing, approvals and recovery, security and operations, plus "
            "adjacent technologies such as Microsoft Fabric and Power BI, Azure infrastructure and SharePoint templates. "
            "Platform guides cover canvas apps, cloud flows, Copilot Studio agents, Copilot Managed Runtime and Dataverse for Teams. "
            "This early public preview gives you the trade-offs, the evidence you need and how to pick tools that fit the job.",
            PDF_STYLES["lead"],
        )
    )
    flowables.append(Spacer(1, 4))
    flowables.append(
        CalloutBox(
            [
                Paragraph(
                    "This book is written by the <a href=\""
                    + html.escape(NEUTRALITY_LINK, quote=True)
                    + "\">author of ALM4Dataverse</a> and uses <b>ALM4Dataverse</b> as the primary enterprise implementation route. "
                    "It says so plainly. Custom Azure DevOps pipelines and custom GitHub Actions workflows are compared on their "
                    "native capabilities and on what you would have to build and maintain to match ALM4Dataverse, and "
                    "ALM4Dataverse's own responsibilities and limits are called out where they matter.",
                    PDF_STYLES["callout_body"],
                )
            ],
            FRAME_WIDTH,
            background=YELLOW_SOFT,
            border=colors.HexColor("#cbb55a"),
            title="Perspective · using ALM4Dataverse",
            title_color=colors.HexColor("#4d421a"),
        )
    )
    flowables.append(Spacer(1, 10))
    flowables.append(
        Paragraph(
            "Every chapter starts with the general explanation and trade-offs, then sets out <b>Implementation with "
            "ALM4Dataverse</b> guidance linked to the shared <b>ALM4Dataverse implementation setup</b> baseline, followed by a "
            "<b>Capability and extension comparison</b> for custom Azure DevOps pipelines and custom GitHub Actions workflows. "
            "Those alternatives are covered for capability and extension effort, not as parallel implementation manuals. "
            "Power Platform Pipelines and manual export/import don't fit enterprise ALM. Manual export/import depends on a person, "
            "is non-repeatable, gives weak review, audit and evidence and cannot enforce build identity, settings or approvals. "
            "Power Platform Pipelines is an in-product, maker-led, single-solution deployment tool with managed-target and "
            "licensing constraints, one development environment per solution, no multi-solution dependency builds, no arbitrary "
            "data, assets or hooks, no custom build logic, limited repository review and no cross-tenant delivery. It suits "
            "simple single-solution cases, not enterprise delivery. Read the "
            "<a href=\"https://alm4dataverse.github.io/enterprise-alm-for-power-platform/stable/approach-comparison/\">comparison of approaches</a> "
            "for the detail.",
            PDF_STYLES["body"],
        )
    )
    flowables.append(
        Paragraph(
            "This edition is generated directly from the same source as the online book, so chapters, diagrams, "
            "tables and references stay in step with the web edition. Links are clickable, headings are bookmarked and "
            "the contents page lists every chapter. The PDF keeps the book's printed notebook layout; an EPUB edition is available "
            "alongside it for e-readers and smaller screens.",
            PDF_STYLES["body"],
        )
    )
    flowables.append(Spacer(1, 4))
    flowables.append(
        CalloutBox(
            [
                Paragraph(
                    "<b>Preview - We're working on it!</b> This book is an early public preview. Content, comparisons "
                    "and examples are still being reviewed and may change.",
                    PDF_STYLES["callout_body"],
                )
            ],
            FRAME_WIDTH,
            background=YELLOW,
            border=colors.HexColor("#cbb55a"),
            title="Preview edition 1.0 · 2026",
            title_color=colors.HexColor("#4d421a"),
        )
    )
    flowables.append(Spacer(1, 14))
    flowables.append(HRFlowable(width="100%", thickness=1.2, color=INK, spaceBefore=2, spaceAfter=8))
    flowables.append(
        Paragraph(
            "Every chapter ends with official Microsoft Learn, Azure DevOps, GitHub, Entra, PAC CLI and Power Platform "
            "references, plus a related-reading list. Check licensing, preview status and platform limits against current "
            "official documentation before making a design decision.",
            PDF_STYLES["body"],
        )
    )
    return flowables


def _build_pdf(
    chapters: list[_Chapter],
    output_dir: Path,
    out_path: Path,
    *,
    stats_text: str = "77 chapters · 25+ diagrams",
) -> None:
    _setup_styles()
    logo = output_dir / "assets" / "images" / "logo.png"
    doc = _EbookBuilder(str(out_path), logo_path=logo, stats_text=stats_text)
    story: list[Flowable] = [
        Spacer(1, 0.1),
        NextPageTemplate("front"),
        PageBreak(),
    ]
    story.extend(_front_matter_story())
    story.append(PageBreak())
    story.append(Paragraph("Contents", PDF_STYLES["contents_title"]))
    toc = TableOfContents()
    toc.levelStyles = [PDF_STYLES["toc_chapter"], PDF_STYLES["toc_section"]]
    toc.dotsMinLevel = 0
    story.append(toc)
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())

    for idx, chapter in enumerate(chapters):
        story.append(PageBreak())
        h1_para, _ = _add_headings_flowables(story, chapter, section_counter=[])
        if h1_para is not None:
            story.append(h1_para)
            story.append(
                HRFlowable(
                    width=108,
                    thickness=3.6,
                    color=YELLOW,
                    spaceBefore=-7,
                    spaceAfter=8,
                    hAlign="LEFT",
                )
            )
        # The block walker skips the original H1, which is added above.
        blocks = _html_blocks_to_flowables(chapter.article, chapter, output_dir)
        story.extend(blocks)

    doc.multiBuild(story)


# ---------------------------------------------------------------------------
# EPUB assembly
# ---------------------------------------------------------------------------

EPUB_CSS = """
@page { margin: 5% 6%; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  color: #24314d;
  line-height: 1.56;
  font-size: 1em;
  padding: 0 1.2em;
}
h1, h2, h3, h4 {
  color: #1c2f54;
  page-break-after: avoid;
  break-after: avoid;
}
h1 {
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 1.65em;
  line-height: 1.18;
  letter-spacing: -0.02em;
  margin: 1.2em 0 0.7em;
  padding-bottom: 0.28em;
  border-bottom: 0.28em solid #f0d95a;
}
h1:first-child { margin-top: 0.2em; }
h2 {
  font-size: 1.26em;
  line-height: 1.25;
  margin: 1.4em 0 0.4em;
  padding-bottom: 0.15em;
  border-bottom: 1px solid #c9bfa3;
}
h3 { font-size: 1.08em; margin: 1.1em 0 0.3em; }
h4 { font-size: 1em; margin: 0.9em 0 0.25em; }
p { margin: 0 0 0.72em; }
a {
  color: #1c2f54;
  text-decoration: underline;
  text-decoration-color: #c8493c;
}
strong, b { color: #1c2f54; }
code, kbd, samp, pre {
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
}
code {
  background: #f4eedc;
  color: #7a2e25;
  padding: 0 0.15em;
  border-radius: 2px;
  font-size: 0.88em;
}
pre {
  background: #f6f1df;
  border: 1px solid #d7cdb2;
  border-left: 3px solid #c8493c;
  padding: 0.65em 0.75em;
  margin: 0.85em 0 1em;
  font-size: 0.8em;
  line-height: 1.4;
  white-space: pre-wrap;
  word-wrap: break-word;
  overflow-wrap: anywhere;
}
pre code {
  background: transparent;
  color: #1c2f54;
  padding: 0;
  font-size: 1em;
}
ul, ol { margin: 0.45em 0 0.9em; padding-left: 1.45em; }
li { margin: 0 0 0.3em; }
li p { margin: 0 0 0.25em; }
blockquote {
  margin: 0.9em 0;
  padding: 0.45em 0.85em;
  border-left: 3px solid #c8493c;
  background: #f7f2e2;
  color: #364563;
  font-style: italic;
}
.admonition {
  margin: 1em 0;
  padding: 0.65em 0.85em;
  border: 1px solid #d2c8ac;
  border-left: 4px solid #c8493c;
  border-radius: 2px;
  background: #fffdf4;
  page-break-inside: avoid;
}
.admonition.tip { border-left-color: #c9ad32; background: #fffdf0; }
.admonition.warning, .admonition.caution, .admonition.danger { border-left-color: #c8493c; background: #fff6e8; }
.admonition.important { border-left-color: #1c2f54; background: #fff9ed; }
.admonition-title {
  margin: 0 0 0.35em;
  color: #a63a2f;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 0.76em;
  font-weight: bold;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.admonition p:last-child, .admonition ul:last-child, .admonition ol:last-child { margin-bottom: 0; }
.enterprise-alm-footnote {
  margin: 1.4em 0 1.5em;
  padding: 0.6em 0.85em 0.65em;
  border: 1px dashed #b8ae93;
  border-left: 3px solid #cbb55a;
  background: #faf7ea;
  color: #364563;
  font-size: 0.88em;
  line-height: 1.5;
}
.enterprise-alm-footnote__label {
  margin: 0 0 0.35em;
  color: #5f6776;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 0.82em;
  font-weight: bold;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.enterprise-alm-footnote p { margin: 0.45em 0; }
.enterprise-alm-footnote ul, .enterprise-alm-footnote ol { margin: 0.4em 0 0.45em; }
.enterprise-alm-footnote li { margin-bottom: 0.2em; }
.enterprise-alm-footnote p:last-child, .enterprise-alm-footnote ul:last-child { margin-bottom: 0; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0 1.2em;
  font-size: 0.78em;
  line-height: 1.35;
}
thead { display: table-header-group; }
th {
  background: #1c2f54;
  color: #fbf8ea;
  text-align: left;
  font-weight: bold;
  padding: 0.4em 0.45em;
  border: 1px solid #1c2f54;
}
td {
  padding: 0.4em 0.45em;
  border: 1px solid #d2c8ac;
  vertical-align: top;
}
tbody tr:nth-child(even) td { background: #f6f1e2; }
p.diagram { text-align: center; margin: 0.9em 0 0.25em; page-break-inside: avoid; break-inside: avoid; }
img { max-width: 100%; height: auto; }
img[src$=".svg"] { width: 100%; max-width: 36em; height: auto; }
em { color: #364563; }
p.caption { text-align: center; color: #5f6776; font-style: italic; font-size: 0.88em; margin-top: 0.15em; }
hr { border: 0; border-top: 2px solid #f0d95a; margin: 1.3em 0; }
/* Front matter and title page */
.frontmatter { padding-top: 1.2em; }
.frontmatter .kicker {
  color: #a63a2f;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 0.76em;
  font-weight: bold;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 0.7em;
}
.frontmatter h1 {
  font-size: 2em;
  border-bottom: 0.26em solid #f0d95a;
  margin-bottom: 0.4em;
}
.frontmatter .subtitle { font-size: 1.15em; color: #364563; margin-bottom: 1.1em; }
.frontmatter .preview-note {
  border: 1px solid #cbb55a;
  background: #f0d95a;
  color: #4d421a;
  padding: 0.7em 0.85em;
  margin: 1em 0;
  font-weight: bold;
}
.frontmatter .perspective-note {
  border: 1px solid #cbb55a;
  border-left: 4px solid #c8513c;
  background: #fff9ed;
  padding: 0.7em 0.85em;
  margin: 1em 0;
}
.frontmatter .edition {
  margin-top: 1.6em;
  color: #5f6776;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 0.78em;
}
.approach-tabs {
  margin: 1em 0 1.2em;
  padding: 0.65em 0.85em 0.75em;
  border: 1px solid #d2c8ac;
  border-left: 4px solid #f0d95a;
  background: #fffdf4;
}
.approach-tabs .tab-label {
  margin: 0.9em 0 0.35em;
  padding-top: 0.55em;
  border-top: 1px solid #e5dcc5;
  color: #a63a2f;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 0.8em;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.approach-tabs .tab-label:first-child { margin-top: 0; padding-top: 0; border-top: 0; }
.approach-tabs .tab-content p:last-child,
.approach-tabs .tab-content ul:last-child,
.approach-tabs .tab-content ol:last-child { margin-bottom: 0; }
""".strip()


def _epub_frontmatter_html(chapter_count: int, stats_text: str) -> str:
    return f"""<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">
<head>
<title>{html.escape(BOOK_TITLE)}</title>
<link rel="stylesheet" type="text/css" href="../styles/enterprise-alm.css"/>
</head>
<body>
<div class="frontmatter">
  <p class="kicker">Enterprise ALM for Power Platform · Using ALM4Dataverse</p>
  <h1>{html.escape(BOOK_TITLE)}</h1>
  <p class="subtitle">{html.escape(BOOK_SUBTITLE)}</p>
  <p>A practical, opinionated enterprise ALM reference for Power Platform, Dynamics 365 and Copilot apps on Dataverse. It follows the whole lifecycle, from environments and solutions to source control, builds, deployment settings and identities, configuration data and assets, testing, approvals and recovery, security and operations, plus adjacent technologies such as Microsoft Fabric and Power BI, Azure infrastructure and SharePoint templates. Platform guides cover canvas apps, cloud flows, Copilot Studio agents, Copilot Managed Runtime and Dataverse for Teams. This early public preview gives you the trade-offs, the evidence you need and the tools that fit the job.</p>
  <div class="preview-note">Preview - We're working on it! This book is an early public preview; content, comparisons and examples are still being reviewed and may change.</div>
  <div class="perspective-note"><strong>Perspective · using ALM4Dataverse.</strong> This book is written by the <a href="{html.escape(NEUTRALITY_LINK, quote=True)}">author of ALM4Dataverse</a> and uses <strong>ALM4Dataverse</strong> as the primary enterprise implementation route. It says so plainly. Custom Azure DevOps pipelines and custom GitHub Actions workflows are compared on their native capabilities and on what you would have to build and maintain to match ALM4Dataverse, and ALM4Dataverse's own responsibilities and limits are called out where they matter.</div>
  <p>Every chapter starts with the general explanation and trade-offs, then sets out <strong>Implementation with ALM4Dataverse</strong> guidance linked to the shared <strong>ALM4Dataverse implementation setup</strong> baseline, followed by a <strong>Capability and extension comparison</strong> for custom Azure DevOps pipelines and custom GitHub Actions workflows. Those alternatives are covered for capability and extension effort, not as parallel implementation manuals. Power Platform Pipelines and manual export/import don't fit enterprise ALM. Manual export/import depends on a person, is non-repeatable, gives weak review, audit and evidence and cannot enforce build identity, settings or approvals. Power Platform Pipelines is an in-product, maker-led, single-solution deployment tool with managed-target and licensing constraints, one development environment per solution, no multi-solution dependency builds, no arbitrary data, assets or hooks, no custom build logic, limited repository review and no cross-tenant delivery. It suits simple single-solution cases, not enterprise delivery. Read the <a href="https://alm4dataverse.github.io/enterprise-alm-for-power-platform/stable/approach-comparison/">comparison of approaches</a> for the detail.</p>
  <p>This edition is generated directly from the same source as the online book, so chapters, diagrams, implementation guidance, comparison sections, tables and references stay in step with the web edition. Links and table-of-contents navigation work in e-readers. Typography and colours follow the notebook style as far as each reading system allows; your e-reader's font, spacing and theme controls still win where they need to.</p>
  <p class="edition">Preview edition 1.0 · {BOOK_YEAR} · {chapter_count} chapters · {stats_text.split(' · ', 1)[-1] if ' · ' in stats_text else stats_text}<br/>alm4dataverse.github.io/enterprise-alm-for-power-platform</p>
</div>
</body>
</html>
"""


def _clean_epub_article(
    chapter: _Chapter,
    output_dir: Path,
    image_assets: dict[Path, str],
) -> tuple[str, list[tuple[str, str]]]:
    soup = BeautifulSoup(str(chapter.article), "html.parser")
    # Remove headerlinks and any source/edit chrome.
    for unwanted in soup.select("a.headerlink, .md-source-file, script, style, .md-nav, .md-toc"):
        unwanted.decompose()
    # Keep heading ids for deep links, drop other ids that could collide? keep ids harmless.
    for anchor in soup.find_all("a", href=True):
        href = str(anchor.get("href", ""))
        if href.startswith("#__codelineno") or anchor.get("name", "").startswith("__codelineno"):
            anchor.unwrap()
            continue
        if href.startswith("#"):
            continue
        if _is_external_href(href):
            continue
        # Resolve internal docs links against the built output layout.
        parsed = urlparse(href)
        target_rel = (chapter.html_path.parent / parsed.path).resolve()
        try:
            rel_to_output = target_rel.relative_to(output_dir.resolve())
            target_html = rel_to_output
            if target_html.name == "":
                target_html = target_html / "index.html"
            # Directories may be referenced with trailing slash from built relative links.
            if target_rel.is_dir():
                target_rel = target_rel / "index.html"
            built_rel = target_rel.relative_to(output_dir.resolve()).as_posix()
        except (ValueError, OSError):
            anchor["href"] = urljoin(chapter.page_url, href)
            continue
        # Map built html path to chapter file.
        chapter_map = getattr(chapter, "_epub_chapter_files", {})
        if built_rel in chapter_map:
            anchor["href"] = f"../{chapter_map[built_rel]}" + (f"#{parsed.fragment}" if parsed.fragment else "")
        else:
            anchor["href"] = urljoin(chapter.page_url, href)
    # Images: collect and rewrite relative asset path.
    for img in soup.find_all("img"):
        src = str(img.get("src", ""))
        asset = _resolve_asset(src, chapter, output_dir)
        if asset is None:
            img["src"] = urljoin(chapter.page_url, src)
            continue
        key = asset.resolve()
        if key not in image_assets:
            suffix = asset.suffix.lower() or ".png"
            name = f"images/{re.sub(r'[^A-Za-z0-9._-]+', '-', asset.stem)}{suffix}"
            # Avoid name collisions
            if name in image_assets.values():
                name = f"images/{asset.stem}-{len(image_assets)+1}{suffix}"
            image_assets[key] = name
        img["src"] = "../" + image_assets[key]
        img["alt"] = _clean_text(str(img.get("alt", "")))
    # Convert Material tab sets into sequential labelled sections for e-readers.
    for tabset in list(soup.select("div.tabbed-set")):
        label_nodes = tabset.select(".tabbed-labels > label")
        blocks = tabset.select(".tabbed-content > .tabbed-block")
        if not blocks:
            blocks = tabset.find_all("div", class_="tabbed-block")
        labels = [_clean_text(label.get_text(" ", strip=True)) for label in label_nodes]
        section = soup.new_tag("section")
        section["class"] = "approach-tabs"
        for idx, block in enumerate(blocks):
            if idx < len(labels) and labels[idx]:
                label_tag = soup.new_tag("div")
                label_tag["class"] = "tab-label"
                label_tag.string = labels[idx]
                section.append(label_tag)
            wrapper = soup.new_tag("div")
            wrapper["class"] = "tab-content"
            for child in list(block.children):
                wrapper.append(child.extract())
            section.append(wrapper)
        tabset.replace_with(section)
    # Remove header/footer navigation if any.
    for sel in [".md-content__inner > .md-source-file", ".md-typeset > .footnote "]:
        for node in soup.select(sel):
            node.decompose()
    # Normalise code blocks: keep preformatted text only, strip syntax spans/line anchors.
    for pre in soup.find_all("pre"):
        text = pre.get_text("", strip=False)
        text = "\n".join(line.rstrip() for line in text.splitlines())
        pre.clear()
        new_code = soup.new_tag("code")
        new_code.string = text
        pre.append(new_code)
    # Treat diagram and figure caption paragraphs with classes for styling.
    for p in soup.find_all("p"):
        classes = p.get("class") or []
        if isinstance(classes, str):
            classes = classes.split()
        changed = False
        if p.find("img") and not _clean_text(p.get_text(" ", strip=True)):
            if "diagram" not in classes:
                classes.append("diagram")
                changed = True
        if re.match(r"^Figure\s+\d+\.", _clean_text(p.get_text(" ", strip=True))):
            if "caption" not in classes:
                classes.append("caption")
                changed = True
        if changed:
            p["class"] = classes
    # Remove empty paragraphs.
    for p in soup.find_all("p"):
        if not p.get_text(strip=True) and not p.find("img"):
            p.decompose()
    body_html = str(soup)
    body_html = re.sub(r"^<article[^>]*>", "", body_html)
    body_html = re.sub(r"</article>\s*$", "", body_html)
    # Extract H2 anchors for the fine-grained table of contents.
    toc_items: list[tuple[str, str]] = []
    for h2 in soup.find_all("h2"):
        if h2.get("id"):
            toc_items.append((h2.get("id"), _clean_text(h2.get_text(" ", strip=True))))
    return body_html, toc_items


def _epub_chapter_xhtml(chapter: _Chapter, body_html: str) -> str:
    return f"""<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">
<head>
<title>{html.escape(chapter.title)}</title>
<link rel="stylesheet" type="text/css" href="../styles/enterprise-alm.css"/>
</head>
<body>
{body_html}
</body>
</html>
"""


def _build_epub(
    chapters: list[_Chapter],
    output_dir: Path,
    out_path: Path,
    *,
    stats_text: str = "77 chapters · 25+ diagrams",
) -> None:
    from ebooklib import epub

    # Build a mapping from built HTML relative path to EPUB chapter filename.
    chapter_map = {ch.built_rel.as_posix(): ch.chapter_file for ch in chapters}
    for ch in chapters:
        setattr(ch, "_epub_chapter_files", chapter_map)

    book = epub.EpubBook()
    identifier = str(
        uuid.uuid5(uuid.NAMESPACE_URL, f"{BOOK_URL}#{len(chapters)}")
    )
    book.set_identifier(identifier)
    book.set_title(BOOK_TITLE)
    book.set_language("en-GB")
    book.add_author(BOOK_AUTHOR)
    book.add_metadata("DC", "publisher", "ALM4Dataverse")
    book.add_metadata("DC", "date", f"{date.today().isoformat()}")
    book.add_metadata(
        "DC",
        "description",
        f"{BOOK_TITLE}: {BOOK_SUBTITLE}. Covers the whole lifecycle, with Implementation with ALM4Dataverse guidance and "
        "capability and extension comparisons for custom Azure DevOps pipelines and custom GitHub Actions workflows.",
    )
    book.add_metadata(
        "DC",
        "subject",
        "Enterprise ALM for Power Platform; Using ALM4Dataverse; Dynamics 365; Copilot apps; Dataverse; application lifecycle management; "
        "ALM4Dataverse; Azure DevOps; GitHub Actions",
    )

    cover_bytes = _make_cover_jpeg(output_dir, stats_text)
    book.set_cover("cover.jpg", cover_bytes)

    image_assets: dict[Path, str] = {}
    chapter_items: list[epub.EpubHtml] = []
    for ch in chapters:
        body_html, _toc_items = _clean_epub_article(ch, output_dir, image_assets)
        item = epub.EpubHtml(
            title=ch.title,
            file_name=ch.chapter_file,
            lang="en-GB",
            content=_epub_chapter_xhtml(ch, body_html),
        )
        item.add_link(href="../styles/enterprise-alm.css", rel="stylesheet", type="text/css")
        book.add_item(item)
        chapter_items.append(item)

    # Add referenced images.
    for asset_path, asset_name in sorted(image_assets.items(), key=lambda item: item[1]):
        media_type = mimetypes.guess_type(asset_path.name)[0] or "application/octet-stream"
        if asset_path.suffix.lower() == ".svg":
            media_type = "image/svg+xml"
        item = epub.EpubItem(
            uid=asset_name.replace("/", "-").replace(".", "-"),
            file_name=asset_name,
            media_type=media_type,
            content=asset_path.read_bytes(),
        )
        book.add_item(item)

    css_item = epub.EpubItem(
        uid="enterprise-alm-css",
        file_name="styles/enterprise-alm.css",
        media_type="text/css",
        content=EPUB_CSS.encode("utf-8"),
    )
    book.add_item(css_item)

    front_item = epub.EpubHtml(
        title="About this book",
        file_name="text/about.xhtml",
        lang="en-GB",
        content=_epub_frontmatter_html(len(chapters), stats_text),
    )
    front_item.add_link(href="../styles/enterprise-alm.css", rel="stylesheet", type="text/css")
    book.add_item(front_item)

    book.toc = (
        epub.Link("text/about.xhtml", "About this book", "about"),
        *(epub.Link(ch.chapter_file, ch.title, ch.slug) for ch in chapters),
    )
    book.spine = [
        "cover",
        front_item,
        *chapter_items,
    ]
    book.add_item(epub.EpubNcx())
    nav_item = epub.EpubNav()
    nav_item.add_link(href="styles/enterprise-alm.css", rel="stylesheet", type="text/css")
    book.add_item(nav_item)
    epub.write_epub(str(out_path), book, {})


def _make_cover_jpeg(output_dir: Path, stats_text: str = "77 chapters · 25+ diagrams") -> bytes:
    from PIL import Image as PILImage, ImageDraw, ImageFont

    width, height = 1600, 2400
    bg = _hex_to_rgb(PAPER_HEX)
    img = PILImage.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img, "RGBA")

    # Grid
    grid_line = (78, 111, 155, 22)
    step = 80
    for x in range(0, width + 1, step):
        draw.line([(x, 0), (x, height)], fill=grid_line, width=2)
    for y in range(0, height + 1, step):
        draw.line([(0, y), (width, y)], fill=grid_line, width=2)

    ink = _hex_to_rgb(INK_HEX)
    ink_soft = _hex_to_rgb(INK_SOFT_HEX)
    red = _hex_to_rgb(RED_HEX)
    red_deep = _hex_to_rgb(RED_DEEP_HEX)
    yellow = _hex_to_rgb(YELLOW_HEX)
    muted = _hex_to_rgb(MUTED_HEX)
    paper_deep = _hex_to_rgb(PAPER_DEEP_HEX)
    yellow_text = _hex_to_rgb("#4d421a")

    # Margin rule and holes
    margin_x = 186
    draw.line([(margin_x - 88, 86), (margin_x - 88, height - 86)], fill=red, width=5)
    for hole_y in (330, 650, 970, 1290, 1610, 1930):
        draw.ellipse(
            (margin_x - 136, hole_y - 21, margin_x - 94, hole_y + 21),
            fill=paper_deep,
            outline=(185, 176, 152),
            width=3,
        )

    font_dir = Path(__file__).resolve().parent
    try:
        import reportlab

        rl_fonts = Path(reportlab.__file__).resolve().parent / "fonts"
    except Exception:
        rl_fonts = font_dir
    regular_path = rl_fonts / "Vera.ttf"
    bold_path = rl_fonts / "VeraBd.ttf"

    def load_font(path: Path | None, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        if path and path.exists():
            try:
                return ImageFont.truetype(str(path), size)
            except Exception:
                pass
        return ImageFont.load_default()

    def text_w(text: str, font: ImageFont.ImageFont) -> int:
        try:
            return int(draw.textlength(text, font=font))
        except Exception:
            box = draw.textbbox((0, 0), text, font=font)
            return box[2] - box[0]

    f_top = load_font(regular_path, 30)
    f_title = load_font(bold_path, 132)
    f_title2 = load_font(bold_path, 100)
    f_preview = load_font(regular_path, 58)
    f_sub = load_font(regular_path, 48)
    f_author = load_font(bold_path, 46)
    f_meta = load_font(regular_path, 30)

    # Top labels
    draw.text((margin_x, 150), "ENTERPRISE ALM FOR POWER PLATFORM", font=f_top, fill=ink)
    right_label = "PREVIEW EDITION 1.0  ·  2026"
    draw.text((width - 130 - text_w(right_label, f_top), 150), right_label, font=f_top, fill=muted)
    draw.line([(margin_x, 210), (width - 130, 210)], fill=ink, width=4)

    # Logo
    logo_path = output_dir / "assets" / "images" / "logo.png"
    if logo_path.exists():
        try:
            with PILImage.open(logo_path) as logo:
                logo = logo.convert("RGBA")
                logo.thumbnail((170, 170), PILImage.Resampling.LANCZOS)
                img.paste(logo, (110, 270), logo)
        except Exception:
            pass

    # Sticky note rotated with alpha layer
    note = PILImage.new("RGBA", (650, 210), (0, 0, 0, 0))
    nd = ImageDraw.Draw(note)
    nd.rectangle((8, 8, 636, 190), fill=yellow + (255,), outline=(203, 181, 90, 255), width=4)
    f_note1 = load_font(bold_path, 34)
    f_note2 = load_font(regular_path, 30)
    nd.text((28, 44), "Preview - We're working on it!", font=f_note1, fill=yellow_text + (255,))
    nd.text((28, 104), "Early public preview", font=f_note2, fill=yellow_text + (255,))
    note = note.rotate(-2.8, expand=True, resample=PILImage.Resampling.BICUBIC)
    img.paste(note, (width - 735, 270), note)

    # Main title with highlighter
    y_title = 930
    draw.rectangle((margin_x - 10, y_title + 132, margin_x + 1190, y_title + 186), fill=yellow + (235,))
    draw.text((margin_x, y_title), "Enterprise ALM", font=f_title, fill=ink)
    draw.text((margin_x, y_title + 170), "for Power Platform", font=f_title2, fill=ink)

    # Subtitle
    y_sub = y_title + 385
    f_sub_bold = load_font(bold_path, 46)
    draw.text((margin_x, y_sub), "Using ALM4Dataverse", font=f_sub_bold, fill=ink, stroke_width=1, stroke_fill=ink)
    draw.text((margin_x, y_sub + 82), "A practical enterprise ALM reference for", font=f_sub, fill=ink_soft)
    draw.text((margin_x, y_sub + 146), "Power Apps, Dynamics 365 and Copilot apps", font=f_sub, fill=ink_soft)
    draw.line([(margin_x, y_sub + 230), (margin_x + 580, y_sub + 230)], fill=yellow, width=14)
    draw.line([(margin_x, y_sub + 258), (margin_x + 300, y_sub + 258)], fill=red, width=5)

    # Footer
    draw.text((margin_x, height - 390), BOOK_AUTHOR, font=f_author, fill=ink)
    draw.text(
        (margin_x, height - 322),
        "ALM4Dataverse · Preview edition 1.0",
        font=f_meta,
        fill=muted,
    )
    draw.text((margin_x, height - 272), "alm4dataverse.github.io/enterprise-alm-for-power-platform", font=f_meta, fill=muted)
    right_footer = stats_text
    draw.text((width - 130 - text_w(right_footer, f_meta), height - 322), right_footer, font=f_meta, fill=muted)

    buffer = io.BytesIO()
    img.save(buffer, format="JPEG", quality=92, optimize=True)
    return buffer.getvalue()


def build_enterprise_alm_ebooks(
    *,
    output_dir: Path,
    nav: list[Any],
    site_url: str,
    version: str = "latest",
    ref: str = "main",
) -> list[Path]:
    """Generate PDF and EPUB editions into ``output_dir/ebook``."""
    _setup_styles()
    chapters = _load_chapters(output_dir, nav, site_url)
    diagram_dir = output_dir / "assets" / "diagrams"
    diagram_count = len(list(diagram_dir.glob("*.svg"))) if diagram_dir.is_dir() else 0
    stats_text = (
        f"{len(chapters)} chapters · {diagram_count} diagrams"
        if diagram_count
        else f"{len(chapters)} chapters"
    )
    ebook_dir = output_dir / "ebook"
    ebook_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = ebook_dir / PDF_FILENAME
    epub_path = ebook_dir / EPUB_FILENAME
    _build_pdf(chapters, output_dir, pdf_path, stats_text=stats_text)
    _build_epub(chapters, output_dir, epub_path, stats_text=stats_text)
    print(
        f"Built Enterprise ALM for Power Platform ebooks for {version} ({ref}): "
        f"{pdf_path.stat().st_size // 1024} KiB PDF, {epub_path.stat().st_size // 1024} KiB EPUB."
    )
    return [pdf_path, epub_path]
