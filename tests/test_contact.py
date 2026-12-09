"""keep.md 18~20 — 문의

문의를 보내면 DB 에 제출이 저장되고 메일이 나간다. 이 테스트는 테스트 DB · 테스트 메일함에서만 돈다.
(제출 저장 · 메일 발송은 화면에 보이지 않아 keep.md 에서 제외했다.)
"""
from . import observe
from .base import BakeryTestCase


class ContactTests(BakeryTestCase):
    def test_18_contact_form_fields(self):
        """18: 입력칸 subject · your_name · your_email · purpose · body, purpose 는 Comment · Question · Feedback 중에서 고른다"""
        self.check("contact", "contact_form", observe.contact_form(self.client))

    def test_19_valid_submission_shows_thanks(self):
        """19: 올바른 값으로 보내면 「Thanks!」 「We've received your message…」 감사 화면이 뜬다"""
        self.check("contact", "contact_ok", observe.contact_ok(self.client))

    def test_20_empty_submission_shows_error(self):
        """20: 비운 값으로 보내면 감사 화면 없이 폼이 다시 나오고 「This field is required.」가 보인다"""
        self.check("contact", "contact_invalid", observe.contact_invalid(self.client))
