# 지킬 기능 체크리스트 (keep)

한 줄 = 유저가 하는 일 → 보이는 결과.
요청(`request.md`)의 유지할 기능 여덟 줄에, 서버 응답으로 확인된 줄을 더해 합쳤다.
줄 끝의 값은 2022년 원본(.venv · 예제 데이터)의 응답에서 직접 꺼낸 값이다.

- 확인 방법: 원본 DB를 복사해 그 복사본에 Django 요청 클라이언트로 요청했다(원본 DB는 건드리지 않았다). 날짜는 2026-12-09
- 제외한 것: 화면에 바로 보이지 않는 결과(문의 메일 발송 · 제출 저장 · 검색어 기록), 예제 데이터에 값이 없어 보이지 않는 것(빵 재료), 한 쪽에 다 담겨 확인되지 않는 것(쪽 나눔), 개발 설정에서만 열리는 주소

## 1. 메뉴 (요청)
1. 홈 `/`을 연다 → 제목 "Welcome to the Wagtail Bakery!"가 보이고, 위 메뉴에 Breads · Locations · Blog · Gallery · Contact Us · About 여섯이 있다
2. 메뉴의 여섯 주소(/breads/ · /locations/ · /blog/ · /gallery/ · /contact-us/ · /about/)를 연다 → 모두 200으로 열린다
3. 좁은 화면에서 ☰ 단추로 메뉴가 열린다 → **서버 응답으로 확인한 것은 단추 마크업까지다**(`navbar-toggle` · `data-toggle="collapse"` · `data-target="#main-navigation"`, 대상 `#main-navigation`이 있다). 실제로 열리는지는 jQuery · bootstrap.js가 도는 브라우저에서 봐야 한다

## 2. 블로그 (요청)
4. `/blog/`를 연다 → 글 여섯이 최신 게시일 순서로 나온다
   - icelandic-baking (March 21, 2019) → desserts-benefits (Feb. 24, 2019) → bread-circuses (Feb. 14, 2019) → joy-baking-soda (Feb. 8, 2019) → sliced-bread (Feb. 2, 2019) → wild-yeast (Jan. 12, 2019)
5. 목록과 글 상세에 게시일과 글쓴이 이름이 보인다 (예: wild-yeast는 Roberta Johnson, Jan. 12, 2019)
6. `/blog/`에 태그 여덟이 보인다 → baking · dessert · fermentation · fire · grain · sandwich · soda · yeast
7. 태그를 누른다(`/blog/tags/<태그>/`) → 그 태그의 글만 남고 "Viewing all blog posts by"가 보인다
   - baking → sliced-bread
   - dessert → desserts-benefits
   - fermentation → wild-yeast, icelandic-baking
   - fire → bread-circuses
   - grain → icelandic-baking, joy-baking-soda
   - sandwich → sliced-bread
   - soda → joy-baking-soda
   - yeast → wild-yeast, bread-circuses, joy-baking-soda
8. 없는 태그 주소(`/blog/tags/nosuchtag/`)를 연다 → `/blog/`로 302 되돌아가고, 글 여섯이 모두 나오며 안내 `There are no blog posts tagged with "nosuchtag"`가 뜬다

## 3. 빵 (요청)
9. `/breads/`를 연다 → 빵 11개가 한 쪽에 나오고, 빵마다 Origin과 Type이 보인다. 목록 순서는 이름 거꾸로(Bolani → … → Anadama)이다
   - Bolani — Afghanistan · Flatbread
   - Black bread — Scandinavia · Rye bread
   - Bhakri — India Pakistan · Unleavened Flatbread  (상세 화면에는 "India"로 보인다)
   - Bazin — Libya · Unleavened bread
   - Bammy — Jamaica · Flatbread
   - Baguette — France · Yeast bread
   - Bagel — Polish/Ashkenazi Jewish · Yeast bread
   - Arepa — South America (Northern) · Cornbread
   - Appam — India (Kerala) Sri Lanka · Varies widely  (상세 화면에는 "India (Kerala)"로 보인다)
   - Anpan — Japan · Sweet bun
   - Anadama — United States (New England) · Yeast bread
10. 빵 상세를 연다(예: `/breads/bolani/`) → 제목, Origin(Afghanistan), Type(Flatbread)이 보인다

## 4. 매장 (요청)
11. `/locations/`를 연다 → 매장 여섯이 있다. **주소 이름과 화면 제목이 다르다**
    - /locations/akranes/ → Akranes
    - /locations/new-york/ → Hof
    - /locations/hofn/ → Höfn
    - /locations/reykjavik/ → Reykjavik
    - /locations/wellington/ → Selfoss
    - /locations/london/ → Vik
12. 매장 상세를 연다 → "Opening hours"에 요일별 영업시간이 보이고, 쉬는 날은 Closed이다
    - 예 akranes: MON 9 a.m.-6 p.m. · TUES 9-8 p.m. · WED 6 a.m.-6 p.m. · THUR 9 a.m.-10 p.m. · FRI 9-6 p.m. · SAT 9 a.m.-1 p.m. · SUN Closed
    - 예 wellington(Selfoss): TUES Closed. london(Vik): FRI Closed
13. 영업 상태 문구가 서버의 현재 요일 · 시각에 따라 바뀐다 (시각을 고정해 확인했다)
    - 수요일 12:00 → 여섯 매장 모두 "This location is currently open"
    - 일요일 12:00 → london(Vik)만 "This location is currently open", 나머지 다섯은 "Sorry, this location is currently closed"
    - 수요일 03:00 → 여섯 매장 모두 "Sorry, this location is currently closed"

## 5. 검색 (요청)
14. 위 검색창에 단어를 넣는다 → 맞는 글 · 빵 · 매장이 나온다. 폼은 `/search`로 GET `q`를 보낸다
    - bread → 빵(bagel, black-bread)과 글(bread-circuses, icelandic-baking, joy-baking-soda, sliced-bread)
    - yeast → wild-yeast
    - Akranes → /locations/akranes/ 와 /breads/bazin/
    - Reykjavik → /locations/reykjavik/ · Hofn → /locations/hofn/ · Höfn → /locations/hofn/
    - Vik → /locations/london/ · Hof → /locations/new-york/ · Selfoss → /locations/wellington/
    - cake → 매장 여섯과 글 sliced-bread · desserts-benefits
15. 어디에도 없는 말(zzzqq · Wagtail)을 검색한다 → "No results found"가 나온다
16. 매장 이름은 **화면 제목**으로 찾는다 → London · Wellington · New York을 검색하면 "No results found"가 나온다(제목이 Vik · Selfoss · Hof이기 때문이다). 원본의 동작이다
17. 검색어 없이 `/search/`를 연다 → 결과가 비어 있고 "No results found" 문구도 없다

## 6. 문의 (요청)
18. `/contact-us/`를 연다 → 입력칸 subject · your_name · your_email · purpose · body가 있고, purpose는 Comment · Question · Feedback 중에서 고른다
19. 올바른 값으로 문의를 보낸다 → 감사 화면 "Thanks!" · "We've received your message and will get back to you shortly."가 뜬다
20. 비운 값으로 보낸다 → 감사 화면이 뜨지 않고 폼이 다시 나오며 "This field is required."가 보인다

## 7. 외부 연동 API (요청)
21. `/api/v2/pages/`를 연다 → 전체 30개(`meta.total_count`; 한 번에 20개씩 주고 `limit`은 20까지만 받는다 — 21~30번째는 `offset=20`으로), 항목마다 키는 id · meta · title이다. 첫 항목은 "Welcome to the Wagtail Bakery!"(id 60, base.HomePage, slug home), 이어서 Breads · Anadama · Anpan · Appam …
22. 항목의 meta에는 type · detail_url · html_url · slug · first_published_at · locale이 있다. 주소 값은 `http://127.0.0.1:8000/…`로 나온다
23. `/api/v2/pages/?type=…`으로 거른다 → breads.BreadPage 11개, blog.BlogPage 6개, locations.LocationPage 6개
24. `/api/v2/images/`를 연다 → 37개(키 id · meta · title). `/api/v2/documents/`는 0개다

## 8. 데이터 (요청)
25. DB의 페이지는 31개(홈 위 루트 페이지 포함, API 응답으로는 30), 이미지는 37개다

## 9. 그 밖에 유저가 보는 화면
26. 홈에 대표 섹션 셋이 나온다 → Breads(Anadama · Anpan · Appam · Arepa), Locations(Hof · Reykjavik · Vik), Blog(Tracking Wild Yeast · Bread and Circuses · The Great Icelandic Baking Show · The Joy of (Baking) Soda · The Greatest Thing Since Sliced Bread · Desserts with Benefits)
27. 화면 아래에 푸터가 나온다 → "Copyright … The Wagtail Bakery, 2019. All rights reserved."와 문구 "If you read a lot you're well read / If you eat a lot you're well bread."
28. `/gallery/` · `/about/`을 연다 → 200으로 열린다. `/sitemap.xml`은 200, XML(`application/xml`)이다

---

# 테스트 계획 (4부 · 기능 고정 2단계)

위 28줄마다 **무엇을 확인하나**와 **무슨 데이터를 넣나**를 정한다. 줄 하나가 테스트 하나이고, 이름은 `test_<줄번호 두 자리>_<이름>`이다(예: `test_04_blog_order`).

## 모든 테스트에 같은 것
- **테스트 DB**: 원본 서버와 같은 예제 데이터를 넣는다 — `bakerydemo/base/fixtures/bakerydemo.json`을 `loaddata` 하고, 검색을 위해 `update_index`까지 한다(`load_initial_data.py`가 하는 일과 같다). 실제 `bakerydemodb`는 쓰지 않는다.
- **확인 방식**: 응답에서 유저가 보는 **글 · 순서 · 링크**만 뽑아 견준다. HTML 태그 · 클래스 · 속성은 보지 않는다. 예외는 API(JSON이라 키와 값을 그대로 본다)와 상태 코드 · 이동(302)이다.
- **기대값**: 원본(태그 `legacy-start` + `.venv`)의 실제 응답에서 꺼내 `tests/expected/`에 파일로 둔다. 테스트 코드에 값을 직접 적지 않는다. 위 28줄의 값은 그 출처를 미리 확인한 것이다.
- **시각 고정**: 영업 상태는 `locations/models.py:185`의 `datetime.now()`를 고정해 확인한다(수 12:00 = 2026-12-09 12:00, 일 12:00 = 2026-12-13 12:00, 수 03:00 = 2026-12-09 03:00).
- **DB에 기록이 남는 줄**(14~17 검색 → `Query` 기록, 19 문의 → 메일): 테스트 DB에서만 돈다. 메일은 테스트용 메일함(`mail.outbox`)이 받는다.
- **버그는 지킨다**: 11 · 16(매장은 화면 제목으로 찾는다), 9(목록이 이름 거꾸로), 9의 Bhakri · Appam(목록과 상세의 Origin이 다르다)은 원본 그대로 기대값에 넣는다.

## 줄마다 확인할 결과와 넣을 데이터

| 줄 | 확인할 결과 (유저가 보는 것) | 넣을 데이터 | 기대값 파일 |
|---|---|---|---|
| 1 | `/`의 제목 글, 위 메뉴 글 여섯과 그 순서 | 예제 데이터 | `menu.json` |
| 2 | 메뉴 여섯 주소가 모두 200 | 예제 데이터 | `menu.json` |
| 3 | **테스트하지 않는다.** 서버 응답으로는 단추 마크업까지만 보이고 이는 HTML 세부라서다. 열림은 브라우저에서 눈으로 | — | — |
| 4 | `/blog/`의 글 제목 여섯과 순서, 게시일 글 | 예제 데이터(글 6, 게시일 서로 다름) | `blog.json` |
| 5 | 목록과 상세에서 게시일 · 글쓴이 글(wild-yeast: Roberta Johnson, Jan. 12, 2019) | 예제 데이터 | `blog.json` |
| 6 | `/blog/`의 태그 글 여덟 | 예제 데이터(태그 8) | `blog.json` |
| 7 | 태그 여덟 각각의 `/blog/tags/<태그>/`: 남는 글 제목 목록(순서 포함)과 "Viewing all blog posts by" | 예제 데이터 | `blog.json` |
| 8 | `/blog/tags/nosuchtag/`: 302, 이동 주소 `/blog/`, 이동한 화면에 글 여섯 + 안내 글 | 예제 데이터 | `blog.json` |
| 9 | `/breads/`의 빵 11개: 이름 순서, 빵마다 Origin · Type 글 | 예제 데이터(빵 11) | `breads.json` |
| 10 | `/breads/bolani/` 상세의 제목 · Origin · Type. Bhakri · Appam도 같이 본다(상세가 목록과 다르다) | 예제 데이터 | `breads.json` |
| 11 | `/locations/` 여섯 주소가 각각 열리고 화면 제목이 위 표와 같다 | 예제 데이터(매장 6) | `locations.json` |
| 12 | 상세의 "Opening hours" 요일별 글(akranes · wellington · london을 대표로, 쉬는 날 Closed) | 예제 데이터 | `locations.json` |
| 13 | 시각 셋(수 12:00 · 일 12:00 · 수 03:00)마다 매장 여섯의 영업 상태 문구 | 예제 데이터 + 시각 고정 | `locations.json` |
| 14 | 검색어(bread · yeast · Akranes · Reykjavik · Hofn · Höfn · Vik · Hof · Selfoss · cake)마다 결과 주소 목록 | 예제 데이터 + `update_index` | `search.json` |
| 15 | zzzqq · Wagtail → "No results found" | 같음 | `search.json` |
| 16 | London · Wellington · New York → "No results found"(원본의 동작) | 같음 | `search.json` |
| 17 | `/search/`(검색어 없음) → 결과 없음, "No results found" 글도 없음 | 같음 | `search.json` |
| 18 | `/contact-us/`의 입력칸 이름 다섯과 purpose의 고르는 값 셋 | 예제 데이터 | `contact.json` |
| 19 | 올바른 값(다섯 칸 모두)을 POST → "Thanks!" · "We've received your message…" 글(메일은 화면에 보이지 않아 위 「제외한 것」에 따라 보지 않는다) | 예제 데이터 + 올바른 제출 값 | `contact.json` |
| 20 | 빈 값 POST → 감사 글 없음, 폼 다시, "This field is required." | 같음 | `contact.json` |
| 21 | `/api/v2/pages/`: 항목 30, 항목 키(id · meta · title), 첫 항목과 이어지는 제목 순서 | 예제 데이터 | `api.json` |
| 22 | 항목 meta의 키 여섯과 주소 값(`http://127.0.0.1:8000/…`) | 예제 데이터(사이트 호스트 값 포함) | `api.json` |
| 23 | `?type=…` 셋의 개수 11 · 6 · 6 | 예제 데이터 | `api.json` |
| 24 | `/api/v2/images/` 37(키 id · meta · title), `/api/v2/documents/` 0 | 예제 데이터(이미지 37) | `api.json` |
| 25 | DB 쪽 수: 페이지 31 · 이미지 37 | 예제 데이터 | `api.json` |
| 26 | 홈의 섹션 셋과 각 항목 제목 | 예제 데이터 | `home.json` |
| 27 | 푸터의 저작권 글과 문구 두 줄 | 예제 데이터 | `home.json` |
| 28 | `/gallery/` · `/about/` 200, `/sitemap.xml` 200 + `application/xml` | 예제 데이터 | `home.json` |

## 정해 둔 것과 걸리는 것
- **빵 이미지 파일이 없다**: 예제 데이터의 이미지 행은 있어도 파일은 테스트 환경에 없을 수 있다. 화면 글에는 영향이 없을 것으로 보나 직접 확인하지 못했다(추측). 만들 때 확인한다.
- **API 주소 값**: `127.0.0.1:8000`이 예제 데이터의 Site 설정에서 오는지, 테스트 호스트에 따라 바뀌는지는 만들 때 확인한다. 바뀌면 Site를 원본 값에 맞춘다.
- **파일 쓰기**: `tests/expected/`는 권한 파일이 막고 있어 3단계에서 기대값을 쓸 때 정해야 한다.
