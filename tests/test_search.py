"""keep.md 14~17 — 검색

검색은 검색어를 DB 에 기록한다. 이 테스트는 테스트 DB 에서만 돌아서 실제 DB 에는 남지 않는다.
결과 순서는 점수 계산에 따라 달라질 수 있어, 결과는 정렬해서 견준다(어떤 글 · 빵 · 매장이 나오느냐를 본다).
"""
from . import observe
from .base import BakeryTestCase, load_expected, norm

FOUND = ["bread", "yeast", "Akranes", "Reykjavik", "Hofn", "Höfn", "Vik", "Hof", "Selfoss", "cake"]
NOT_FOUND = ["zzzqq", "Wagtail"]
BY_SLUG_NOT_FOUND = ["London", "Wellington", "New York"]


class SearchTests(BakeryTestCase):
    def _check_terms(self, terms):
        observed = observe.search(self.client)
        for term in terms:
            with self.subTest(term=term):
                self.assertEqual(norm(observed[term]), load_expected("search")["search"][term])

    def test_14_search_finds_posts_breads_locations(self):
        """14: 검색어에 맞는 글 · 빵 · 매장이 나온다"""
        self._check_terms(FOUND)

    def test_15_search_without_match(self):
        """15: 어디에도 없는 말은 「No results found」가 나온다"""
        self._check_terms(NOT_FOUND)

    def test_16_location_is_found_by_title_not_by_address_name(self):
        """16: 매장은 화면 제목으로 찾는다 — London · Wellington · New York 은 결과가 없다.

        원본 그대로 지키는 것(버그처럼 보이지만 원본의 동작이다): 주소 이름이 아니라 화면 제목(Vik · Selfoss · Hof)을 색인한다.
        """
        self._check_terms(BY_SLUG_NOT_FOUND)

    def test_17_empty_search(self):
        """17: 검색어 없이 열면 결과가 비어 있고 「No results found」 문구도 없다"""
        self.check("search", "search_empty", observe.search_empty(self.client))
