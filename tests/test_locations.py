"""keep.md 11~13 — 매장"""
from . import observe
from .base import BakeryTestCase


class LocationTests(BakeryTestCase):
    def test_11_location_titles(self):
        """11: 매장 여섯 주소가 열리고 화면 제목이 나온다.

        원본 그대로 지키는 것: 주소 이름과 화면 제목이 다르다
        (new-york → Hof, wellington → Selfoss, london → Vik, hofn → Höfn).
        """
        self.check("locations", "location_titles", observe.location_titles(self.client))

    def test_12_opening_hours(self):
        """12: 상세의 「Opening hours」에 요일별 영업시간이 보이고 쉬는 날은 Closed 다"""
        self.check("locations", "location_hours", observe.location_hours(self.client))

    def test_13_open_or_closed_text(self):
        """13: 시각(수 12:00 · 일 12:00 · 수 03:00)에 따라 영업 상태 문구가 바뀐다.

        시각을 고정해서 본다(locations/models.py 의 datetime.now() 가 서버의 현재 시각이라서).
        """
        self.check("locations", "location_open", observe.location_open(self.client))
