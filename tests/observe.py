"""화면과 응답에서 「유저가 보는 것」을 꺼내는 관찰 함수 모음.

- 같은 함수를 원본(옛 판)에서 돌려 기대값을 만들고, 테스트는 올린 판에서 돌려 기대값과 견준다.
- 보이는 글 · 순서 · 링크만 본다. HTML 태그와 속성은 보지 않는다(API 는 JSON 이라 키와 값을 본다).
- 줄 번호는 notes/keep.md 의 번호다.
"""
from .base import Page, fixed_clock
from .htmltext import Doc

try:
    from wagtail.images.models import Image
except ImportError:  # pragma: no cover
    Image = None

MENU_URLS = ["/breads/", "/locations/", "/blog/", "/gallery/", "/contact-us/", "/about/"]
TAGS = ["baking", "dessert", "fermentation", "fire", "grain", "sandwich", "soda", "yeast"]
BREAD_DETAILS = ["bolani", "bhakri", "appam-hoppers"]  # 목록과 상세의 Origin 이 다른 둘(bhakri · appam)을 포함
LOCATIONS = ["akranes", "new-york", "hofn", "reykjavik", "wellington", "london"]
SEARCH_TERMS = [
    "bread", "yeast", "Akranes", "Reykjavik", "Hofn", "Höfn", "Vik", "Hof", "Selfoss", "cake",  # 14
    "zzzqq", "Wagtail",                                                                         # 15
    "London", "Wellington", "New York",                                                         # 16
]
# 날짜는 2026-12-09(수). 일요일은 2026-12-13
CLOCKS = {
    "wed_1200": (2026, 12, 9, 12, 0),
    "sun_1200": (2026, 12, 13, 12, 0),
    "wed_0300": (2026, 12, 9, 3, 0),
}
CONTACT_OK = {
    "subject": "Hello",
    "your_name": "Test User",
    "your_email": "test@example.com",
    "purpose": "Comment",
    "body": "Nice bread.",
}


def _page(client, url):
    response = client.get(url)
    return response, Doc(response.content.decode("utf-8"))


# ---------------------------------------------------------------- 1~3 메뉴
def menu_nav(client):
    """1: 홈 제목과 위 메뉴(글, 주소, 순서)"""
    _, doc = _page(client, "/")
    return {"h1": doc.captured("h1"), "menu": doc.anchors("nav")}


def menu_status(client):
    """2: 메뉴 여섯 주소의 상태 코드"""
    return {url: client.get(url).status_code for url in MENU_URLS}


# ---------------------------------------------------------------- 4~8 블로그
def _blog_cards(doc):
    return [a for a in doc.anchors("main") if a[1].startswith("/blog/") and "/tags/" not in a[1]]


def blog_list(client):
    """4 · 5: 글 카드(링크 · 제목 · 소개 · 게시일 · 글쓴이)를 보이는 순서대로"""
    response, doc = _page(client, "/blog/")
    # 카드 하나의 글: 링크 글자(제목 + 소개 + 게시일 by 글쓴이)
    return {"status": response.status_code, "cards": _blog_cards(doc)}


def blog_post_meta(client):
    """5: 글 상세에 게시일과 글쓴이가 보인다(wild-yeast)"""
    _, doc = _page(client, "/blog/wild-yeast/")
    return {"h1": doc.captured("h1"), "lines": [l for l in doc.lines("main") if "Roberta" in l or "2019" in l]}


def blog_tags(client):
    """6: /blog/ 의 태그 링크"""
    _, doc = _page(client, "/blog/")
    return [a for a in doc.anchors("main") if "/tags/" in a[1]]


def blog_tag_pages(client):
    """7: 태그마다 남는 글(주소 순서)과 안내 글"""
    result = {}
    for tag in TAGS:
        response, doc = _page(client, "/blog/tags/%s/" % tag)
        result[tag] = {
            "status": response.status_code,
            "viewing": doc.text_with("Viewing all blog posts by", "main"),
            "posts": [a[1] for a in _blog_cards(doc)],
        }
    return result


def blog_unknown_tag(client):
    """8: 없는 태그는 /blog/ 로 되돌아가고 안내가 뜬다"""
    first = client.get("/blog/tags/nosuchtag/")
    response, doc = _page(client, "/blog/")
    return {
        "first_status": first.status_code,
        "first_location": first["Location"] if first.has_header("Location") else None,
        "message": doc.text_with("no blog posts tagged"),
        "posts": [a[1] for a in _blog_cards(doc)],
    }


# ---------------------------------------------------------------- 9~10 빵
def bread_list(client):
    """9: 빵 목록(링크, 이름, Origin, Type)을 보이는 순서대로"""
    response, doc = _page(client, "/breads/")
    cards = [a for a in doc.anchors("main") if a[1].startswith("/breads/") and a[1] != "/breads/"]
    return {"status": response.status_code, "h1": doc.captured("h1"), "cards": cards}


def bread_detail(client):
    """10: 빵 상세에 제목 · Origin · Type 이 보인다"""
    result = {}
    for slug in BREAD_DETAILS:
        response, doc = _page(client, "/breads/%s/" % slug)
        result[slug] = {"status": response.status_code, "h1": doc.captured("h1"), "lines": doc.lines("main")}
    return result


# ---------------------------------------------------------------- 11~13 매장
def location_titles(client):
    """11: 매장 여섯 주소와 화면 제목(주소 이름 ≠ 화면 제목 — 원본 그대로)"""
    result = {}
    for slug in LOCATIONS:
        response, doc = _page(client, "/locations/%s/" % slug)
        result[slug] = {"status": response.status_code, "h1": doc.captured("h1")}
    return result


def location_hours(client):
    """12: 상세의 Opening hours(요일별, 쉬는 날은 Closed)"""
    result = {}
    for slug in LOCATIONS:
        _, doc = _page(client, "/locations/%s/" % slug)
        result[slug] = {"heading": doc.captured("h3"), "hours": doc.captured("time")}
    return result


def location_open(client):
    """13: 고정한 시각마다 매장 여섯의 영업 상태 문구"""
    result = {}
    for name, clock in CLOCKS.items():
        with fixed_clock(*clock):
            row = {}
            for slug in LOCATIONS:
                _, doc = _page(client, "/locations/%s/" % slug)
                row[slug] = [l for l in doc.lines("main") if "this location is currently" in l.lower()]
            result[name] = row
    return result


# ---------------------------------------------------------------- 14~17 검색
def search(client):
    """14~17: 검색어마다 결과(제목 줄, 링크 주소)와 안내 글. 결과 순서는 비교하지 않으려 정렬해 둔다"""
    result = {}
    for term in SEARCH_TERMS:
        response, doc = _page(client, "/search/?q=" + term)
        message = [l for l in doc.lines("main") if l in ("No results found", "You didn’t search for anything!")]
        result[term] = {
            "status": response.status_code,
            "titles": sorted(doc.captured("h4")),
            "links": sorted(a[1] for a in doc.anchors("main")),
            "message": message,
        }
    return result


def search_empty(client):
    """17: 검색어 없이 열면 결과 없음, 「No results found」도 없다"""
    response, doc = _page(client, "/search/")
    return {
        "status": response.status_code,
        "no_results_text": doc.text_with("No results found", "main"),
        "links": [a[1] for a in doc.anchors("main")],
    }


# ---------------------------------------------------------------- 18~20 문의
def contact_form(client):
    """18: 입력칸과 purpose 의 고르는 값"""
    response, doc = _page(client, "/contact-us/")
    fields = [name for tag, name, kind in doc.controls("main") if name and name != "csrfmiddlewaretoken" and kind != "submit"]
    return {
        "status": response.status_code,
        "fields": fields,
        "labels": doc.captured("label"),
        "options": doc.captured("option"),
    }


def contact_ok(client):
    """19: 올바른 값으로 보내면 감사 화면"""
    response = client.post("/contact-us/", CONTACT_OK, follow=True)
    doc = Doc(response.content.decode("utf-8"))
    return {"status": response.status_code, "h1": doc.captured("h1"), "lines": doc.lines("main")}


def contact_invalid(client):
    """20: 비운 값으로 보내면 감사 화면 없이 폼이 다시 나오고 오류가 보인다"""
    response = client.post("/contact-us/", {}, follow=True)
    doc = Doc(response.content.decode("utf-8"))
    return {
        "status": response.status_code,
        "thanks": doc.text_with("Thanks", "main"),
        "errors": doc.text_with("This field is required.", "main"),
        "labels": doc.captured("label"),
    }


# ---------------------------------------------------------------- 21~25 API · 데이터
def _json(client, url):
    response = client.get(url)
    return response.status_code, response.json()


def _all_pages(client):
    """API 는 한 번에 20개까지만 준다(limit 최대 20). 20개씩 이어서 모두 모은다."""
    items = []
    total = None
    offset = 0
    while total is None or offset < total:
        _, data = _json(client, "/api/v2/pages/?limit=20&offset=%d" % offset)
        total = data["meta"]["total_count"]
        items.extend(data["items"])
        offset += 20
    return total, items


def api_pages(client):
    """21: /api/v2/pages/ — 기본 응답(한 번에 몇 개, 전체 몇 개), 항목 키, 전체 항목의 순서"""
    status, data = _json(client, "/api/v2/pages/")
    total, items = _all_pages(client)
    return {
        "status": status,
        "default_total_count": data["meta"]["total_count"],
        "default_count": len(data["items"]),
        "item_keys": sorted({k for item in items for k in item}),
        "total_count": total,
        "count": len(items),
        "items": [[i["id"], i["title"], i["meta"]["type"], i["meta"]["slug"]] for i in items],
    }


def api_meta(client):
    """22: meta 의 키와 주소 값"""
    _, items = _all_pages(client)
    full = {"items": items}
    first = full["items"][0]
    return {
        "meta_keys": sorted(first["meta"].keys()),
        "first_meta": first["meta"],
        "detail_urls": [i["meta"]["detail_url"] for i in full["items"]],
        "html_urls": [i["meta"]["html_url"] for i in full["items"]],
    }


def api_types(client):
    """23: type 으로 거른 개수"""
    result = {}
    for t in ("breads.BreadPage", "blog.BlogPage", "locations.LocationPage"):
        _, data = _json(client, "/api/v2/pages/?type=" + t)
        result[t] = data["meta"]["total_count"]
    return result


def api_images_documents(client):
    """24: 이미지 목록과 문서 목록"""
    items, offset, total = [], 0, None
    while total is None or offset < total:
        _, data = _json(client, "/api/v2/images/?limit=20&offset=%d" % offset)
        total = data["meta"]["total_count"]
        items.extend(data["items"])
        offset += 20
    _, documents = _json(client, "/api/v2/documents/")
    return {
        "images_total": total,
        "images_count": len(items),
        "image_keys": sorted({k for item in items for k in item}),
        "image_titles": [i["title"] for i in items],
        "documents_total": documents["meta"]["total_count"],
    }


def data_counts(client):
    """25: DB 의 페이지(루트 포함)와 이미지 수"""
    return {"pages": Page.objects.count(), "images": Image.objects.count()}


# ---------------------------------------------------------------- 26~28 그 밖의 화면
def home(client):
    """26: 홈의 대표 섹션(글 줄)"""
    response, doc = _page(client, "/")
    return {"status": response.status_code, "lines": doc.lines("main")}


def footer(client):
    """27: 푸터의 글"""
    _, doc = _page(client, "/")
    return {"lines": doc.lines("footer")}


def plain_pages(client):
    """28: 갤러리 · 소개 · sitemap"""
    result = {}
    for url in ("/gallery/", "/about/", "/sitemap.xml"):
        response = client.get(url)
        result[url] = [response.status_code, response["Content-Type"].split(";")[0]]
    return result


# 기대값 파일 하나에 담는 관찰들
GROUPS = {
    "menu": [menu_nav, menu_status],
    "blog": [blog_list, blog_post_meta, blog_tags, blog_tag_pages, blog_unknown_tag],
    "breads": [bread_list, bread_detail],
    "locations": [location_titles, location_hours, location_open],
    "search": [search, search_empty],
    "contact": [contact_form, contact_ok, contact_invalid],
    "api": [api_pages, api_meta, api_types, api_images_documents, data_counts],
    "home": [home, footer, plain_pages],
}
