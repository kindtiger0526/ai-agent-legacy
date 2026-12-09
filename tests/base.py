"""기능 고정 테스트의 공용 부품.

- 테스트 DB에 원본 서버와 같은 예제 데이터를 넣는다(load_initial_data.py 가 하는 일과 같다).
- 기대값은 tests/expected/<이름>.json 에서 읽는다. 값은 원본(legacy-start + .venv)의 실제 출력이다.
- 이 파일은 옛 판(Wagtail 2.16)과 목표 판(Wagtail 8.1)에서 모두 돌아야 한다.
"""
import json
import os
from contextlib import contextmanager
from datetime import datetime
from unittest import mock

from django.core.management import call_command
from django.test import TestCase

try:  # 목표 판
    from wagtail.models import Page, Site
except ImportError:  # 옛 판
    from wagtail.core.models import Page, Site

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED_DIR = os.path.join(HERE, "expected")
FIXTURE = os.path.join(HERE, "..", "bakerydemo", "base", "fixtures", "bakerydemo.json")


def load_expected(name):
    with open(os.path.join(EXPECTED_DIR, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def norm(obj):
    """튜플 · 숫자 키 같은 것을 JSON 으로 오간 꼴로 맞춘다."""
    return json.loads(json.dumps(obj, ensure_ascii=False))


@contextmanager
def fixed_clock(year, month, day, hour, minute=0):
    """locations/models.py 의 datetime.now() 를 고정한다(영업 중 문구가 시각에 따라 바뀌어서)."""
    fixed = datetime(year, month, day, hour, minute)

    class FixedDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed

    with mock.patch("bakerydemo.locations.models.datetime", FixedDatetime):
        yield


def load_bakery_data():
    """원본 서버와 같은 예제 데이터를 테스트 DB 에 넣는다."""
    # 설치가 만든 기본 사이트와 첫 페이지는 예제 데이터와 겹쳐서 지운다(load_initial_data.py 와 같다)
    Site.objects.filter(hostname="localhost").delete()
    Page.objects.filter(title="Welcome to your new Wagtail site!").delete()
    call_command("loaddata", FIXTURE, verbosity=0)
    call_command("update_index", verbosity=0)


class BakeryTestCase(TestCase):
    """예제 데이터가 들어 있는 테스트 DB 에서 도는 테스트의 바탕."""

    @classmethod
    def setUpTestData(cls):
        load_bakery_data()

    def check(self, group, key, observed):
        """관찰한 값이 원본이 낸 값(기대값)과 같은지 본다."""
        expected = load_expected(group)
        self.assertIn(key, expected, "기대값 파일 %s.json 에 %s 가 없다" % (group, key))
        self.assertEqual(norm(observed), expected[key], "%s.%s 가 원본과 다르다" % (group, key))
