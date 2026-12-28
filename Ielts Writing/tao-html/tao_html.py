"""Tạo NoteWrite.html từ NoteWrite.md. Chạy: python tao-html/tao_html.py

Giao diện nằm ở khuon.txt. Quy ước trong NoteWrite.md:
  ## Tên dạng   + dòng <!-- dạng: id -->            : một dạng bài, có nút riêng
  ## / ### mục  + dòng <!-- dùng cho: id1, id2 -->  : mục hiện ở nhiều dạng (chung = trang đầu)
  *chữ nghiêng* là câu tiếng Anh.
"""
import html
import re
from pathlib import Path

TOOL = Path(__file__).resolve().parent
HERE = TOOL.parent


def inline(text):
    text = html.escape(text, quote=True)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\*(.+?)\*", r'<em lang="en">\1</em>', text)


def cells(line):
    return [inline(c.strip()) for c in line.strip().strip("|").split("|")]


def render(lines, frame=False):
    """Đổi một mục Markdown sang HTML. Trả về (html, ảnh)."""
    out, images, i = [], [], 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line == "---":
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            head, body = rows[0], rows[2:]
            if frame:
                out.append('<ol class="frame">' + "".join(
                    f"<li><h3>{r[0]}</h3><p>{r[1]}</p><p class=\"say\">{r[2]}</p></li>" for r in body) + "</ol>")
            else:
                out.append('<div class="scroll"><table><thead><tr>'
                           + "".join(f"<th>{c}</th>" for c in head) + "</tr></thead><tbody>"
                           + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body)
                           + "</tbody></table></div>")
        elif m := re.match(r"!\[(.*?)\]\((.+?)\)$", line):
            alt, src = html.escape(m[1], quote=True), html.escape(m[2], quote=True)
            images.append(f'<button type="button" class="slide"><img src="{src}" alt="" loading="lazy"><span>{alt}</span></button>')
            i += 1
        elif re.match(r"(- |\d+\. )", line):
            tag = "ul" if line.startswith("- ") else "ol"
            items = []
            while i < len(lines) and (m := re.match(r"(?:- |\d+\. )(.*)", lines[i].strip())):
                items.append(f"<li>{inline(m[1])}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
        elif line.startswith("> "):
            out.append(f'<p class="note">{inline(line[2:])}</p>')
            i += 1
        else:
            out.append(f"<p>{inline(line)}</p>")
            i += 1
    if images:
        out.append(f'<div class="slides">{"".join(images)}</div>')
    return "\n".join(out), bool(images)


def parse(md):
    types, blocks, current = [], [], None
    owner = None
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if m := re.match(r"(#{1,3}) (.+)", line):
            level, title = len(m[1]), m[2].strip()
            tag = re.match(r"<!-- (dạng|dùng cho): (.+?) -->", lines[i + 1].strip()) if i + 1 < len(lines) else None
            if tag:
                i += 1
            if level == 1:
                owner, current = None, None
            elif level == 2 and tag and tag[1] == "dạng":
                owner = tag[2].strip()
                current = {"title": title, "id": owner, "lines": []}
                types.append(current)
            else:
                if level == 2:
                    owner = None
                pages = [p.strip() for p in tag[2].split(",")] if tag else [owner] if owner else None
                if not pages:
                    raise SystemExit(f'Mục "{title}" thiếu dòng <!-- dùng cho: ... -->')
                current = {"title": title, "pages": pages, "owner": owner or "", "lines": []}
                blocks.append(current)
        elif current is not None:
            current["lines"].append(line)
        i += 1
    known = {t["id"] for t in types} | {"chung"}
    for b in blocks:
        if bad := set(b["pages"]) - known:
            raise SystemExit(f'Mục "{b["title"]}" ghi dạng không có: {", ".join(bad)}')
    return types, blocks


def main():
    types, blocks = parse((HERE / "NoteWrite.md").read_text(encoding="utf-8"))
    heads = "".join(
        f'<div class="intro" data-type="{t["id"]}" data-title="{html.escape(t["title"], quote=True)}">'
        f'{render(t["lines"])[0]}</div>' for t in types)
    body = []
    for b in blocks:
        frame = b["title"].startswith("Khung")
        content, has_images = render(b["lines"], frame)
        kind = "frame-block" if frame else "slide-block" if has_images and b["title"].startswith("Slide") else "card"
        body.append(f'<section class="{kind}" data-pages="{" ".join(b["pages"])}" data-owner="{b["owner"]}">'
                    f'<h2>{inline(b["title"])}</h2>\n{content}</section>')
    page = (TOOL / "khuon.txt").read_text(encoding="utf-8")
    page = page.replace("<!--DANG-->", heads).replace("<!--MUC-->", "\n".join(body))
    (HERE / "NoteWrite.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"Xong: NoteWrite.html ({len(types)} dạng, {len(blocks)} mục)")


if __name__ == "__main__":
    main()
