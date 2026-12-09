"""keep.md 1~3 — 메뉴"""
from . import observe
from .base import BakeryTestCase


class MenuTests(BakeryTestCase):
    def test_01_home_title_and_top_menu(self):
        """1: 홈 제목과 위 메뉴 여섯(글 · 주소 · 순서)"""
        self.check("menu", "menu_nav", observe.menu_nav(self.client))

    def test_02_menu_pages_open(self):
        """2: 메뉴의 여섯 주소가 모두 200으로 열린다"""
        self.check("menu", "menu_status", observe.menu_status(self.client))

    # 3(좁은 화면에서 ☰ 단추로 메뉴가 열린다)은 테스트하지 않는다.
    # 서버 응답으로 볼 수 있는 것은 단추 마크업(HTML 세부)뿐이다. jQuery · bootstrap.js 가 도는
    # 브라우저에서 눈으로 확인한다(notes/keep.md 3, harness/CONTRACT.md K2).
