# 문제 기록 (problems) — 초안

`gap.md`의 차이 분석을 문제로 묶은 문서다. **풀 문제는 P1~P11 열한 개 모두**로 정했다. 판단이 필요했던 세 곳(P4 · P5 · P11)은 아래에 정한 내용을 적었다.
문제에 올린 기준: ① 올리기를 막는 줄 ② `keep.md`의 기능을 깨뜨릴 수 있는 줄. 나머지는 맨 아래 「올리지 않은 줄」에 이유와 함께 둔다.

완료 조건(`request.md` · 교안 1부): ① Wagtail 8.1 · Django 6 · Python 3.12로 돈다 ② 유저 기능이 그대로다 ③ API 응답과 DB 데이터가 그대로다 ④ 기준점과 결과가 커밋되어 있다

명령 표기: 명령 창, `modernize\bakerydemo`에서. 목표 가상환경은 새로 만들 `.venv312`다(원본 `.venv`는 그대로 둔다).

## 한눈에 보기

| 문제 | 한 줄 요약 | 연결된 gap | 연결된 keep | 위험 |
|---|---|---|---|---|
| P1 | 판 묶음 — Wagtail · Django · Python 핀과 의존성 사슬 | 1, 2, 3, 5 | 전체 | 높음 |
| P2 | Wagtail 모듈 이동 · 패널 교체 · 마이그레이션 import | 9, 10, 30 | 전체 | 높음 |
| P3 | StreamField JSON 저장과 DB 변환 | 11, 28, 29 | 9, 10, 12, 25, 26 | 높음 |
| P4 | `modeladmin` 제거 | 13 | 전체(앱 시작) | 높음 |
| P5 | 서드파티 패키지 — 푸터 아이콘 · 디버그 툴바 · dotenv | 6, 7, 25, 33 | 27, 앱 시작 | 중간 |
| P6 | 검색 — `Query` 이동 · 색인 · 질의 | 12, 20, 31 | 14~17 | 높음 |
| P7 | 문의 폼 — 주소 검증 · 폼 렌더링 | 18, 23 | 18~20 | 중간 |
| P8 | 외부 연동 API 응답 | 22 | 21~24 | 중간 |
| P9 | 블로그 태그 — 라우트 | 19 | 4~8 | 낮음~중간 |
| P10 | sitemap — 다국어 항목 | (Wagtail 8.1 노트) | 28 | 중간 |
| P11 | ☰ 메뉴 — 지원 끝난 jQuery · bootstrap.js | 26 | 3 | 중간 |

## 얽혀서 함께 풀어야 하는 문제

- **P1 ↔ P2 ↔ P3 ↔ P4 ↔ P6**: Wagtail은 2.16에서 8.1로 **한 번에** 올린다. 판 묶음(P1)을 풀면 같은 순간에 `wagtail.core` import(P2), `StreamField` 저장 방식(P3), `modeladmin`(P4), `Query` 위치(P6)가 모두 깨진다. 하나씩 따로 풀어서는 앱이 뜨지 않는다.
- **P2 ↔ P3**: 마이그레이션 8개가 `wagtail.core.*`를 쓴다(P2). 이 마이그레이션이 돌아야 `StreamField`가 JSON으로 바뀐다(P3). P2를 먼저 풀어야 P3을 확인할 수 있다.
- **P1 → P5, P9**: 디버그 툴바 · 푸터 아이콘 패키지(P5)와 `django-taggit` 판(P9에 영향)은 P1의 판 범위가 정해져야 결정된다.
- **P6은 P2에 의존한다**: `search/views.py`가 `wagtail.core.models`를 import한다(P2).

## 문제

### P1 판 묶음 — Wagtail · Django · Python 핀과 의존성 사슬
- **무엇이 막나**: `wagtail<2.17`, `Django<4.1`, Python 3.10으로 고정돼 있다. 목표 8.1은 Django 5.2 이상, Python 3.11 이상이다. Wagtail 8.1이 요구하는 의존성 열세 개를 올리고 일곱 개를 새로 설치해야 한다(django-taggit 2.1.0→5.0 이상, django-filter 21.1→23.3 이상, DRF 3.15.1→3.18 이상, modelcluster 5.3→6.5 이상 등)
- **근거**: `requirements/base.txt:1,3` · `runtime.txt:1` · `gap.md` 1·2·3·5번과 「Wagtail 8.1이 새로 요구하는 의존성 범위」 표
- **완료 상태**: `.venv312`에 Wagtail 8.1 · Django 6.0 이상 · Python 3.12가 설치되고 `pip check`가 충돌을 알리지 않는다. `requirements/base.txt`의 핀이 목표 판으로 바뀌어 있다
- **확인 방법**: `.\.venv312\Scripts\python.exe -m pip show wagtail django` → Wagtail 8.1 · Django 6.x, `.\.venv312\Scripts\python.exe --version` → 3.12, `.\.venv312\Scripts\python.exe -m pip check` → 충돌 없음
- **얽힘**: P2 · P3 · P4 · P6과 함께 푼다

### P2 Wagtail 모듈 이동 · 패널 교체 · 마이그레이션 import
- **무엇이 막나**: `wagtail.core`, `wagtail.admin.edit_handlers`, `wagtail.images.edit_handlers`, `wagtail.snippets.edit_handlers`와 `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` · `PageChooserPanel`이 Wagtail 5.0에서 제거됐다. 이 import가 하나라도 실패하면 앱이 시작하지 못한다. 마이그레이션 8개도 `wagtail.core.*`를 쓴다
- **근거**: `base/blocks.py:3` · `base/models.py:8,16-17,19` · `blog/models.py:13-16,18` · `breads/models.py:7,10-11,14` · `locations/models.py:9-11,13` · `search/views.py:5` · `navigation_tags.py:3` · `load_initial_data.py:8` · `urls.py:9` · `settings/base.py:60`, 마이그레이션 8개(`gap.md` 30번)
- **완료 상태**: 코드와 마이그레이션에 `wagtail.core`와 제거된 패널 이름이 남아 있지 않고, 앱이 시작한다
- **확인 방법**: `.\.venv312\Scripts\python.exe manage.py check` → 오류 없음, `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` → 빠진 마이그레이션 없음, 파일 검색으로 `wagtail.core`가 0건
- **얽힘**: P1 · P3 · P6과 함께 푼다

### P3 StreamField JSON 저장과 DB 변환
- **무엇이 깨지나**: `StreamField` 일곱 곳에 `use_json_field`가 없다. 목표 판에서는 JSON으로 저장되고, 지금 DB 열은 `text`이다. 변환이 실패하거나 본문이 달라지면 빵 · 매장 · 블로그 · 홈 본문이 깨진다. (이 DB의 `PageRevision`은 0건이라 리비전 이관은 걱정이 없다)
- **근거**: `base/models.py:124,174,306,350` · `blog/models.py:70` · `breads/models.py:101` · `locations/models.py:142` · `bakerydemodb`의 `breads_breadpage.body`가 `text`(`gap.md` 28번), 리비전 0건(`gap.md` 29번)
- **완료 상태**: 올린 DB에서 페이지 31 · 이미지 37 그대로이고, 본문이 있는 화면이 원본과 같다
- **확인 방법**: 올리기 전 `..\bakerydemodb.before`로 DB를 복사해 두고, 올린 뒤 페이지와 이미지 수를 센다(올리기 전 31 · 37). 화면은 `keep.md` 9·10·12·26(빵 · 매장 · 홈)을 열어 원본과 견준다
- **얽힘**: P2 다음에 확인한다. P1 · P6과 함께 푼다

### P4 `modeladmin` 제거
- **무엇이 막나**: `wagtail.contrib.modeladmin`이 Wagtail 6.0에서 제거됐다. 관리 화면용이지만 시작 때 `wagtail_hooks.py`가 이를 import해 앱이 못 뜬다. 외부 패키지 `wagtail-modeladmin` 2.5.0이 있고 Wagtail 7 · 8과 Django 5.2 · 6.0 · 6.1을 표기하지만 설명에 8.1은 없다
- **근거**: `settings/base.py:57` · `base/wagtail_hooks.py:1-2,71-72` · `gap.md` 13번
- **완료 상태**: `modeladmin`을 쓰지 않거나 대체 패키지로 앱이 시작한다. 관리 화면 자체는 범위 밖이므로 화면 동작은 보지 않는다
- **확인 방법**: `.\.venv312\Scripts\python.exe manage.py check` → 오류 없음
- **판단(정함)**: 외부 패키지 `wagtail-modeladmin`을 설치한다. 이유: 코드 수정이 가장 적다. PyPI 설명에 8.1이 없어 호환은 확인하지 못했으므로, 설치한 뒤 `manage.py check`로 보고 안 되면 `wagtail_hooks.py`의 등록을 걷어낸다
- **얽힘**: P1 · P2와 함께 푼다

### P5 서드파티 패키지 — 푸터 아이콘 · 디버그 툴바 · dotenv
- **무엇이 막나 · 깨지나**: `wagtailfontawesome`은 2020년 이후 릴리스가 없고 `pkg_resources`를 쓴다(서버 경고 확인). `base.txt`의 `<1.2` 묶음은 최신 1.2.1도 막는다. `django-debug-toolbar<4`는 Django 4.1까지만 표기하는데, 개발용이면서도 `urls.py` · `settings`에 조건 없이 들어 있어 맞지 않으면 앱이 못 뜬다. `django-dotenv`는 2017년 이후 릴리스가 없다
- **근거**: `base.txt:2,4,5` · `wagtailfontawesome/wagtail_hooks.py:1-2` · `settings/base.py:65-66,78` · `urls.py:11,31` · `templates/includes/head.html:30-31` · `templates/includes/footer.html:9-18` · `gap.md` 6·7·25·33번
- **완료 상태**: 앱이 시작하고, 푸터의 아이콘(`fa-github` 등)이 원본처럼 보인다
- **확인 방법**: `manage.py check` → 오류 없음, 서버를 켜고 아무 화면의 푸터를 열어 아이콘 확인(`keep.md` 27)
- **판단(정함)**: 디버그 툴바는 Django 6.0을 표기한 최신판으로 올린다(코드 수정 없이 핀만 바꾼다). FontAwesome은 최신 1.2.1을 먼저 시도하고, `pkg_resources` 때문에 안 되면 `setuptools`를 맞추거나 CSS를 직접 싣는다. 푸터 아이콘이 원본과 같으면 된다
- **얽힘**: P1의 판 범위에 맞춰 정한다

### P6 검색 — `Query` 이동 · 색인 · 질의
- **무엇이 막나 · 깨지나**: `wagtail.search.models.Query`는 6.0에서 `wagtail.contrib.search_promotions.models`로 옮겨졌고, `urls.py`가 이 뷰를 import해 실패하면 사이트 전체가 못 뜬다. 8.1은 검색 관련 새 의존성 `modelsearch`를 요구한다. 색인은 마이그레이션이 아니라 `update_index`로 만든다. 질의 방식이 바뀌면 검색 결과가 달라진다. 특히 매장은 화면 제목으로 찾는 원본 동작(London은 결과 없음, Vik은 /locations/london/)이다
- **근거**: `search/views.py:6,26-32,38,41` · `urls.py:10` · `settings/base.py:44,179-183` · `load_initial_data.py:42` · `bakerydemodb`의 색인 72건 · `keep.md` 14~17 · `gap.md` 12·20·31번
- **완료 상태**: `keep.md` 14~17의 검색 결과가 원본과 같다(bread · yeast · Akranes · Vik · zzzqq · 빈 검색어 등)
- **확인 방법**: 올린 뒤 `update_index`를 실행하고(`.\.venv312\Scripts\python.exe manage.py update_index`), `/search/?q=bread`, `?q=Vik`, `?q=London`, `?q=zzzqq`를 열어 `keep.md` 14~17과 견준다
- **얽힘**: P2 다음에 확인한다

### P7 문의 폼 — 주소 검증 · 폼 렌더링
- **무엇이 깨지나**: 3.0부터 `to_address` · `from_address`를 검증한다(현재 값은 형식이 맞다). Django 5.0에서 기본 폼 렌더가 바뀌었다는 문서가 있으나 이 템플릿은 필드를 직접 그려 영향이 작을 수 있다(추측)
- **근거**: `base/models.py:342,362` · `templates/base/form_page.html:27-51` · `keep.md` 18~20 · `gap.md` 18·23번
- **완료 상태**: 올바른 값으로 보내면 "Thanks!" 감사 화면이 뜨고, 비운 값으로 보내면 "This field is required."가 보이며 감사 화면이 뜨지 않는다
- **확인 방법**: `/contact-us/`에서 올바른 값 · 빈 값 두 번 보내 `keep.md` 19·20과 견준다. 이 확인은 DB에 제출 기록을 남기므로 복사본 DB에서 한다

### P8 외부 연동 API 응답
- **무엇이 깨지나**: v2는 8.1에서도 지원되지만, 항목 이름과 값(meta의 type · detail_url · html_url 등)이 달라질 수 있다. 8.1은 `django-ninja` · `pydantic`을 새로 요구한다
- **근거**: `settings/base.py:55` · `api.py:13-15` · `keep.md` 21~24 · `gap.md` 22번
- **완료 상태**: `/api/v2/pages/`의 항목 30개와 키(id · meta · title), `?type=` 거르기(11 · 6 · 6), 이미지 37개 · 문서 0개가 원본과 같다
- **확인 방법**: 올리기 전에 원본 응답을 저장해 두고, 올린 뒤 같은 주소를 열어 항목 이름과 값을 견준다

### P9 블로그 태그 — 라우트
- **무엇이 깨질 수 있나**: 태그 주소는 `RoutablePageMixin`의 `@route`로 만든다. 4.0에서 `route`가 `re_path`로 이어지도록 바뀌었고, taggit이 5.0 이상으로 올라간다
- **근거**: `blog/models.py:181-191` · `keep.md` 4~8 · `gap.md` 5·19번
- **완료 상태**: `keep.md` 4~8이 원본과 같다 — 글 여섯의 순서, 태그 여덟, 태그별 글(yeast 세 글 등), 없는 태그는 `/blog/`로 302 · 안내 메시지
- **확인 방법**: `/blog/`와 `/blog/tags/yeast/`, `/blog/tags/nosuchtag/`를 열어 견준다

### P10 sitemap — 다국어 항목
- **무엇이 깨질 수 있나**: `WAGTAIL_I18N_ENABLED = True`라서 Wagtail 8.1에서 sitemap이 모든 언어의 페이지와 대체 링크를 담는다. XML 내용이 달라질 수 있다
- **근거**: `settings/base.py:189` · `urls.py:8,22` · `keep.md` 28 · Wagtail 8.1 노트(`gap.md`의 keep 28 줄)
- **완료 상태**: `/sitemap.xml`이 200 · XML이고 URL 항목이 원본과 같다(달라지면 내가 받아들일지 정한다)
- **확인 방법**: 올리기 전에 원본 `/sitemap.xml`을 저장해 두고, 올린 뒤 같은 주소와 견준다

### P11 ☰ 메뉴 — 지원 끝난 jQuery · bootstrap.js
- **무엇이 깨질 수 있나**: 판을 올리는 데 필수는 아니지만 jQuery 1.12.4와 bootstrap.js 3.3.7은 지원이 끝났고, ☰ 메뉴(`data-toggle="collapse"`)가 여기에 의존한다. 교체하면 동작이 바뀐다
- **근거**: `templates/base.html:42-43` · `templates/includes/header.html:8,23` · `keep.md` 3 · `gap.md` 26번
- **완료 상태**: 좁은 화면에서 ☰를 누르면 메뉴가 열린다(원본과 같다)
- **확인 방법**: 서버를 켜고 브라우저 창 폭을 좁혀 ☰를 눌러 본다. 서버 응답만으로는 열림을 확인하지 못한다
- **판단(정함)**: 이번에는 jQuery 1.12.4 · bootstrap.js 3.3.7을 교체하지 않고 그대로 둔다. 이유: 올리기에 필수가 아니고, 교체하면 ☰ 동작이 달라질 위험만 는다. 후속 과제로 남기고, 완료 상태는 "원본과 같다"로 둔다

## 올리지 않은 줄 (이유)

| gap | 줄 | 이유 |
|---|---|---|
| 4 | Pillow 상한 `<10` | Wagtail 8.1은 `Pillow>=9.1.0`이라 Pillow 자체는 막지 않는다. P1에서 판이 풀리면 같이 풀린다 |
| 8 | 운영 의존성의 낡은 핀(`production.txt`) | 운영 배포는 `request.md`의 완료 조건에 없다. 유저 화면과 API만 다룬다 |
| 14 | `BASE_URL` 미인식 | 알림 메일용이고 화면 기능에 영향이 없다 |
| 15 | `USE_L10N` 제거 | 설정만 무시될 가능성이 높고 기능이 깨지지 않는다(추측) |
| 16 | `STATICFILES_STORAGE` · `DEFAULT_FILE_STORAGE` | 운영 설정에서만 쓴다. 운영은 완료 조건 밖이다 |
| 17 | `elasticsearch5` 백엔드 | 운영 설정에서만 쓴다. 개발은 `database` 백엔드다 |
| 21 | 영업 상태가 서버 시각에 따라 바뀜 | 올리기와 무관하다. 4부에서 테스트할 때 시각을 고정하는 준비 사항이다 |
| 24 | Wagtail 태그 라이브러리 | 제거 항목이 릴리스 노트에 없어 막거나 깨뜨린다는 근거가 없다. 테스트가 깨지면 그때 다룬다(판단 포인트) |
| 27 | IE8용 `html5shiv` · `respond` | 올리기를 막지 않고 기능과 무관하다 |
| 32 | `bakerydemo.json` 재적재 | 실제 DB는 마이그레이션으로 올리고 fixture를 다시 쓰지 않는다. `load_initial_data` 명령의 import 수정은 P2에서 같이 본다 |
