"""HTML을 「유저가 보는 글 · 순서 · 링크」로만 줄이는 읽기 도구.

태그 이름, 클래스, 속성, 들여쓰기가 바뀌어도 이 도구가 내는 값은 같다.
(바뀌면 안 되는 것: 보이는 글, 그 순서, 링크의 글자와 주소)
"""
from html.parser import HTMLParser

# 닫는 태그가 없는 태그
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# 보이지 않는 영역
SKIP = {"script", "style", "head", "noscript", "template"}
# 글만 따로 모아 둘 태그
CAPTURE = {"h1", "h2", "h3", "h4", "time", "label", "option"}

# 영역: (태그, id). id가 None이면 태그만 본다
REGIONS = {
    "body": ("body", None),
    "main": ("main", None),
    "nav": ("nav", "main-navigation"),
    "footer": ("footer", None),
}


def _norm(text):
    return " ".join(text.split())


def _in(path, tag, ident=None):
    return any(t == tag and (ident is None or i == ident) for t, i in path)


class Doc(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self._stack = []          # (태그, id)
        self._lines = []          # (글, 경로)
        self._anchors = []        # (글, href, 경로)
        self._caps = []           # (태그, 글, 경로)
        self._open_a = None
        self._open_caps = []
        self._controls = []       # 입력칸: (태그, name, type, 경로)
        self.feed(html)
        self.close()

    def controls(self, region="main"):
        """입력칸 (태그, name, type)."""
        return [(t, n, k) for t, n, k, p in self._controls if self._match(p, region)]

    # --- 파서 ---
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("input", "select", "textarea"):
            self._controls.append((tag, a.get("name"), a.get("type"), tuple(self._stack)))
        if tag in VOID:
            return
        self._stack.append((tag, a.get("id")))
        if tag == "a":
            self._open_a = [a.get("href"), [], tuple(self._stack)]
        if tag in CAPTURE:
            self._open_caps.append([tag, [], tuple(self._stack)])

    def handle_endtag(self, tag):
        if tag in VOID or tag not in [t for t, _ in self._stack]:
            return
        while self._stack:
            t, _ = self._stack.pop()
            if t == "a" and self._open_a:
                href, texts, path = self._open_a
                self._anchors.append((_norm(" ".join(texts)), href, path))
                self._open_a = None
            if self._open_caps and self._open_caps[-1][0] == t:
                ctag, texts, path = self._open_caps.pop()
                self._caps.append((ctag, _norm(" ".join(texts)), path))
            if t == tag:
                break

    def handle_data(self, data):
        text = _norm(data)
        if not text:
            return
        path = tuple(self._stack)
        if any(t in SKIP for t, _ in path):
            return
        self._lines.append((text, path))
        if self._open_a:
            self._open_a[1].append(text)
        for cap in self._open_caps:
            cap[1].append(text)

    # --- 꺼내 쓰기 ---
    @staticmethod
    def _match(path, region):
        tag, ident = REGIONS[region]
        return _in(path, tag, ident)

    def lines(self, region="main"):
        """보이는 글 줄(위에서 아래 순서)."""
        return [t for t, p in self._lines if self._match(p, region)]

    def anchors(self, region="main"):
        """링크 [글, 주소] (위에서 아래 순서). 글이 없는 링크는 뺀다."""
        return [[t, h or ""] for t, h, p in self._anchors if self._match(p, region) and t]

    def captured(self, tag, region="main"):
        """h1 · h4 · time · label · option 같은 태그의 글."""
        return [t for c, t, p in self._caps if c == tag and self._match(p, region) and t]

    def text_with(self, needle, region="body"):
        """needle 이 들어 있는 보이는 글 줄."""
        return [t for t in self.lines(region) if needle in t]
