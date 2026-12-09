"""keep.md 9~10 — 빵"""
from . import observe
from .base import BakeryTestCase


class BreadTests(BakeryTestCase):
    def test_09_bread_list(self):
        """9: 빵 11개가 한 쪽에 나오고 빵마다 Origin · Type 이 보인다.

        원본 그대로 지키는 것: 목록 순서가 이름 거꾸로(Bolani → … → Anadama)다.
        """
        self.check("breads", "bread_list", observe.bread_list(self.client))

    def test_10_bread_detail(self):
        """10: 빵 상세에 제목 · Origin · Type 이 보인다.

        원본 그대로 지키는 것: Bhakri(목록 India Pakistan / 상세 India),
        Appam(목록 India (Kerala) Sri Lanka / 상세 India (Kerala))은 목록과 상세의 Origin 이 다르다.
        """
        self.check("breads", "bread_detail", observe.bread_detail(self.client))
