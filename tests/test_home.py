"""keep.md 26~28 — 그 밖에 유저가 보는 화면"""
from . import observe
from .base import BakeryTestCase


class HomeTests(BakeryTestCase):
    def test_26_home_sections(self):
        """26: 홈에 대표 섹션 셋(Breads · Locations · Blog)과 각 항목이 나온다"""
        self.check("home", "home", observe.home(self.client))

    def test_27_footer(self):
        """27: 푸터에 저작권 문구와 두 줄 문구가 나온다"""
        self.check("home", "footer", observe.footer(self.client))

    def test_28_gallery_about_sitemap(self):
        """28: /gallery/ · /about/ 는 200, /sitemap.xml 은 200 이고 XML(application/xml)이다"""
        self.check("home", "plain_pages", observe.plain_pages(self.client))
