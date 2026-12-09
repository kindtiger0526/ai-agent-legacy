"""keep.md 4~8 — 블로그"""
from . import observe
from .base import BakeryTestCase


class BlogTests(BakeryTestCase):
    def test_04_blog_list_order(self):
        """4: 글 여섯이 최신 게시일 순서로 나온다(제목 · 소개 · 게시일 · 글쓴이가 한 카드에 보인다)"""
        self.check("blog", "blog_list", observe.blog_list(self.client))

    def test_05_post_shows_date_and_author(self):
        """5: 글 상세에 게시일과 글쓴이가 보인다(wild-yeast: Roberta Johnson, Jan. 12, 2019)"""
        self.check("blog", "blog_post_meta", observe.blog_post_meta(self.client))

    def test_06_blog_tags(self):
        """6: /blog/ 에 태그 여덟이 보인다(링크 글자와 주소 포함)"""
        self.check("blog", "blog_tags", observe.blog_tags(self.client))

    def test_07_tag_pages_keep_only_tagged_posts(self):
        """7: 태그를 누르면 그 태그의 글만 남고 「Viewing all blog posts by」가 보인다"""
        self.check("blog", "blog_tag_pages", observe.blog_tag_pages(self.client))

    def test_08_unknown_tag_goes_back_to_blog(self):
        """8: 없는 태그는 /blog/ 로 되돌아가고, 글 여섯과 안내 문구가 보인다"""
        self.check("blog", "blog_unknown_tag", observe.blog_unknown_tag(self.client))
