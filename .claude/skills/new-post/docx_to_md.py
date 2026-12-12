#!/usr/bin/env python3
"""Print a Word .docx file as Markdown. Standard library only.

Handles headings, bulleted and numbered lists, bold, italic and links.
Images, tables, footnotes and comments are not converted.

Usage: python3 docx_to_md.py path/to/post.docx > post.md
"""

import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"


def is_on(props, tag):
    """True when a run property such as <w:b/> is present and not turned off."""
    node = props.find(W + tag) if props is not None else None
    return node is not None and node.get(W + "val") not in ("0", "false")


def run_text(run):
    parts = []
    for node in run:
        if node.tag == W + "t":
            parts.append(node.text or "")
        elif node.tag == W + "tab":
            parts.append(" ")
        elif node.tag in (W + "br", W + "cr"):
            parts.append("\n")
    text = "".join(parts)
    if not text.strip():
        return text
    props = run.find(W + "rPr")
    marker = ""
    if is_on(props, "b"):
        marker += "**"
    if is_on(props, "i"):
        marker = "*" + marker
    if not marker:
        return text
    # Keep surrounding spaces outside the markers so Markdown parses them
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    return f"{lead}{marker}{text.strip()}{marker[::-1]}{trail}"


def paragraph_text(para, links):
    parts = []
    for node in para:
        if node.tag == W + "r":
            parts.append(run_text(node))
        elif node.tag == W + "hyperlink":
            label = "".join(run_text(r) for r in node.iter(W + "r"))
            url = links.get(node.get(R + "id"))
            parts.append(f"[{label}]({url})" if url and label else label)
    return re.sub(r"[ \t]+", " ", "".join(parts)).strip()


def convert(path):
    with zipfile.ZipFile(path) as docx:
        body = ET.fromstring(docx.read("word/document.xml")).find(W + "body")
        links = {}
        if "word/_rels/document.xml.rels" in docx.namelist():
            rels = ET.fromstring(docx.read("word/_rels/document.xml.rels"))
            for rel in rels.iter(REL + "Relationship"):
                if rel.get("TargetMode") == "External":
                    links[rel.get("Id")] = rel.get("Target")

    blocks = []
    for para in body.iter(W + "p"):
        text = paragraph_text(para, links)
        if not text:
            continue
        props = para.find(W + "pPr")
        style = ""
        in_list = False
        if props is not None:
            style_node = props.find(W + "pStyle")
            style = (style_node.get(W + "val") if style_node is not None else "") or ""
            in_list = props.find(W + "numPr") is not None
        heading = re.fullmatch(r"[Hh]eading\s?(\d)", style)
        if style.lower() == "title":
            blocks.append(("block", "# " + text))
        elif heading:
            blocks.append(("block", "#" * min(int(heading.group(1)) + 1, 6) + " " + text))
        elif in_list or style.lower().startswith("list"):
            blocks.append(("item", "- " + re.sub(r"^[-•*]\s*", "", text)))
        else:
            blocks.append(("block", text))

    lines = []
    previous = None
    for kind, text in blocks:
        # Blank line between blocks, but keep list items together
        if lines and not (kind == "item" and previous == "item"):
            lines.append("")
        lines.append(text)
        previous = kind
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.stdout.write(convert(sys.argv[1]))
