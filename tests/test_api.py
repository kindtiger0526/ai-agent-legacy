"""keep.md 21~25 — 외부 연동 API · 데이터

API 는 한 번에 20개까지만 준다(limit 최대 20). 전체 수는 meta.total_count 로 보고,
전체 항목은 20개씩 이어서 모아 견준다.
"""
from . import observe
from .base import BakeryTestCase


class ApiTests(BakeryTestCase):
    def test_21_api_pages_items(self):
        """21: /api/v2/pages/ — 전체 30개, 항목 키 id · meta · title, 첫 항목은 홈(id 60), 이어서 Breads · Anadama …"""
        self.check("api", "api_pages", observe.api_pages(self.client))

    def test_22_api_pages_meta(self):
        """22: 항목 meta 의 키 여섯과 주소 값(http://127.0.0.1:8000/…)"""
        self.check("api", "api_meta", observe.api_meta(self.client))

    def test_23_api_pages_type_filter(self):
        """23: type 으로 거르면 breads.BreadPage 11 · blog.BlogPage 6 · locations.LocationPage 6"""
        self.check("api", "api_types", observe.api_types(self.client))

    def test_24_api_images_and_documents(self):
        """24: /api/v2/images/ 37개(키 id · meta · title), /api/v2/documents/ 0개"""
        self.check("api", "api_images_documents", observe.api_images_documents(self.client))

    def test_25_data_counts(self):
        """25: DB 의 페이지 31개(홈 위 루트 포함) · 이미지 37개"""
        self.check("api", "data_counts", observe.data_counts(self.client))
