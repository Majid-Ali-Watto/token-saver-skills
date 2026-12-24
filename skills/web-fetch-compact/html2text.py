"""HTML on stdin -> the page's main text on stdout, without menus, sidebars, scripts or footers.

Usage: curl -sSL URL | python3 -I html2text.py [max_chars]   (default 4000)
Only the standard library; reads nothing but stdin.
"""
import re
import sys
from html.parser import HTMLParser

SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "nav", "header", "footer", "aside", "form", "button"}
# Whole words only: "toc" must not match "protocol".
SKIP_ATTR = re.compile(
    r"(?<![a-z])(nav(bar|igation)?|menu|sidebar|breadcrumbs?|toc|footer|header|banner|cookies?|related|skip)(?![a-z])", re.I
)
# never skipped, whatever their class or id says
KEEP_TAGS = {"html", "body", "main", "article", "h1", "h2", "h3", "h4", "h5", "h6"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "section", "article", "table", "dt", "dd"}


class Text(HTMLParser):
    def __init__(self, main_only):
        super().__init__(convert_charrefs=True)
        self.main_only = main_only  # keep only text inside <main>/<article>
        self.inside_main = 0
        self.skip = None  # (tag, depth) of the block being skipped
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        if tag == "main":
            self.skip = None  # inside a wrapper such as class="with-sidebar"
        if self.skip:
            if tag == self.skip[0]:
                self.skip[1] += 1
            return
        a = dict(attrs)
        marks = " ".join(a.get(k) or "" for k in ("class", "id", "role"))
        if tag in SKIP_TAGS or (tag not in KEEP_TAGS and SKIP_ATTR.search(marks)):
            self.skip = [tag, 1]
            return
        if tag in ("main", "article"):
            self.inside_main += 1
        if tag in BLOCK:
            self.out.append("\n")
        if tag in ("h1", "h2", "h3"):
            self.out.append("## ")
        if tag in ("td", "th"):
            self.out.append(" | ")

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip[0]:
                self.skip[1] -= 1
                if self.skip[1] == 0:
                    self.skip = None
            return
        if tag in ("main", "article") and self.inside_main:
            self.inside_main -= 1

    def handle_data(self, data):
        if self.skip or (self.main_only and not self.inside_main):
            return
        self.out.append(re.sub(r"\s+", " ", data))  # source line breaks are not paragraph breaks


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    page = sys.stdin.read()
    p = Text(main_only=bool(re.search(r"<(main|article)\b", page, re.I)))
    p.feed(page)
    text = "".join(p.out)
    lines = (re.sub(r"[ \t\r\f\v]+", " ", line).strip() for line in text.split("\n"))
    text = "\n".join(line for line in lines if line and line != "##")
    print(text[:limit])


main()
