# 차이 분석 (gap) — 2022 원본(Wagtail 2.16 · Django 4.0 · Python 3.10) → 목표(Wagtail 8.1 · Django 6 · Python 3.12)

2026-12-09 작성. 코드는 고치지도 설치하지도 않았다. 설치된 판은 `py -3.12 ..\setup\kituv.py pip list -p .venv`로 봤다.

상태 표기
- 확인: 이 저장소에서 직접 본 것(파일:줄, 명령 출력, DB 읽기)
- 문서: 공식 문서(Wagtail · Django 릴리스 노트, Wagtail 「Upgrading Wagtail」 지원 표)나 PyPI JSON에서 읽은 것
- 추측: 직접 확인하지 못한 것

## 현재 판과 목표

| | 지금(설치본) | 목표가 요구하는 것 | 근거 |
|---|---|---|---|
| Wagtail | 2.16.3 | 8.1 | 지원 표 |
| Django | 4.0.10 | 5.2 / 6.0 / 6.1 (Wagtail 8.1). 6.0은 Python 3.12 이상 | 지원 표 · Django 6.0 노트 |
| Python | 3.10.22 | 3.11 이상 (Wagtail 8.1, `requires_python >=3.11`), 3.12 이상 (Django 6.0) | PyPI wagtail 8.1 · Django 6.0 노트 |

## Wagtail 8.1이 새로 요구하는 의존성 범위 (설치본과 견줌)

출처: https://pypi.org/pypi/wagtail/8.1/json (`requires_dist`), 설치본은 `.venv`의 pip list

| 패키지 | 8.1 요구 | 지금 설치본 | 판정 |
|---|---|---|---|
| Django | >=5.2 | 4.0.10 | 올려야 함 |
| django-modelcluster | >=6.5,<7.0 | 5.3 | 올려야 함 |
| django-taggit | >=5.0,<7 | 2.1.0 | 올려야 함 |
| django-treebeard | >=4.8,<6.0 | 4.7.1 | 올려야 함 |
| djangorestframework | >=3.18.0,<4.0 | 3.15.1 | 올려야 함 |
| django-filter | >=23.3 | 21.1 | 올려야 함 |
| draftjs_exporter | >=7.3.0,<8.0 | 2.1.7 | 올려야 함 |
| beautifulsoup4 | >=4.13.3,<5 | 4.9.3 | 올려야 함 |
| Willow | >=1.11.0,<2 | 1.4.1 | 올려야 함 |
| telepath | >=0.3.1,<1 | 0.3.1 | 맞음 |
| openpyxl | >=3.0.10,<4.0 | 3.1.5 | 맞음 |
| Pillow | >=9.1.0 | 9.5.0 | 맞음(상한 없음) |
| requests | >=2.11.1,<3.0 | 2.34.2 | 맞음 |
| 새로 필요한 것 | django-permissionedforms, django-ninja, pydantic, laces, django-tasks, modelsearch, swapper | 없음 | 새로 설치됨 |
| 더는 요구하지 않는 것 | l18n, xlsxwriter, tablib | 설치됨 | 8.1 요구 목록에 없음 |

## 차이 분석 표

| # | 구분 | 올리기를 막는 것 · 깨질 위험 | 근거 | 영향 keep | 상태 |
|---|---|---|---|---|---|
| 1 | 패키지 | `wagtail>=2.16,<2.17`로 묶여 있다. 목표 8.1은 Django 5.2~6.1, Python 3.11 이상만 지원한다 | `requirements/base.txt:3` · 지원 표(Wagtail 8.1) | 전체 | 확인 |
| 2 | 패키지 | `Django>=4.0,<4.1`로 묶여 있다. Wagtail 5.0이 Django 4.0 지원을 끊었고, 8.1은 Django 5.2 이상을 요구한다 | `base.txt:1` · Wagtail 5.0 노트 · PyPI wagtail 8.1 `Django>=5.2` | 전체 | 확인 |
| 3 | 패키지 | Python 3.10.2로 고정되어 있다. Wagtail 8.1은 3.10을 버렸다 | `runtime.txt:1` · Wagtail 8.1 노트 · PyPI `requires_python >=3.11` | 전체 | 확인 |
| 4 | 패키지 | 2.16.3이 `Pillow<10.0.0`을 요구해 지금 설치본은 9.5.0이다. **하지만 Wagtail 8.1은 `Pillow>=9.1.0`(상한 없음)이라 Pillow는 올리기를 막는 것이 아니다.** 상한은 2.16 때문에 생긴 제약이다. 교안은 "Pillow 9.5에는 3.12용 설치 파일이 없다"고 하지만, PyPI 파일 목록에는 `Pillow-9.5.0-cp312-cp312-win_amd64.whl`이 있다(Windows만 읽었고 다른 OS는 확인하지 못했다) | `wagtail-2.16.3.dist-info/METADATA`(`Pillow (<10.0.0,>=4.0.0)`) · pip list · https://pypi.org/pypi/Pillow/9.5.0/json · https://pypi.org/pypi/wagtail/8.1/json | 이미지 전체(키 21·24·25) | 상한은 확인, 3.12 설치 파일은 문서(Windows만) |
| 5 | 패키지 | 2.16.3이 묶은 범위가 목표 판과 전혀 겹치지 않는다. taggit `<3.0`(설치 2.1.0)인데 8.1은 `>=5.0,<7`. django-filter `<22`(21.1)인데 8.1은 `>=23.3`. DRF `<4`(3.15.1)인데 8.1은 `>=3.18.0`. modelcluster `<6`(5.3)인데 8.1은 `>=6.5,<7`. 위의 「새로 요구하는 의존성 범위」 표대로 열세 개를 올리고 일곱 개를 새로 설치해야 한다 | `METADATA`(Requires-Dist) · pip list · https://pypi.org/pypi/wagtail/8.1/json · Wagtail 4.0 노트(taggit 3.0 이상) | 블로그 태그 4~8, API 21~24 | 문서 확인 |
| 6 | 패키지 | `wagtailfontawesome`은 마지막 릴리스가 1.2.1(2020-01-20)이고 그 뒤로 없다. Wagtail·Django 판 표기가 없고 `wagtail>=1.4.0`(상한 없음)만 요구한다. 설치본 1.1.4는 `pkg_resources`를 쓰며, 서버 실행 때 "pkg_resources is deprecated … removal as early as 2025-11-30" 경고가 이미 떴다. `base.txt:4`의 `<1.2` 묶음은 새 릴리스 1.2.1도 막는다. 1.2.1이 `pkg_resources`를 쓰는지는 확인하지 못했다 | `base.txt:4` · `wagtailfontawesome/wagtail_hooks.py:1-2` · 서버 stderr · https://pypi.org/pypi/wagtailfontawesome/json · `settings/base.py:65` · `templates/includes/head.html:30-31` | 푸터 아이콘 27, 앱 시작 | 경고는 확인, 최신판이 8.1에서 도는지는 추측 |
| 7 | 패키지 | `django-debug-toolbar>=3.2,<4`는 설치본 3.8.1이 Django 3.2 · 4.0 · 4.1만 표기한다. 최신 9.0.0은 `django>=5.2`이고 Django 6.0 · 6.1을 표기한다. 개발용인데 `urls.py`와 `settings/base.py`에 조건 없이 들어 있어 이 패키지가 안 맞으면 앱이 시작하지 못한다 | `base.txt:5` · `urls.py:11,31` · `settings/base.py:66,78` · https://pypi.org/pypi/django-debug-toolbar/3.8.1/json · https://pypi.org/pypi/django-debug-toolbar/json | 앱 시작 | 문서 확인 |
| 8 | 패키지 | 운영 의존성의 낡은 핀: `production.txt:2` `elasticsearch==5.5.3`(Python 3.6까지 표기, 3.12 없음) · `:4` `dj-database-url==0.4.1`(3.5까지) · `:5` `uwsgi>=2.0.17,<2.1`(최신 2.0.31은 Python 표기와 3.12용 파일 없음) · `:6` `psycopg2>=2.7,<3.0`(최신 2.9.13은 3.12 표기) · `:7` `whitenoise>=5.0,<5.1`(Django 3.0까지, 3.8까지) · `:8` `boto3==1.9.189`(3.7까지) · `:9` `google-cloud-storage==1.20.0`(3.7까지) · `:10` `django-storages>=1.8,<1.9`(Django 3.0까지) · `:14` `django-redis==5.2.0`(3.10까지, Django 4.0까지) · `:15` `django_cache_url==2.0.0`(3.5까지). 운영 설정에서만 쓴다 | `requirements/production.txt:2-15` · https://pypi.org/pypi/<패키지>/<판>/json (패키지마다 서브에이전트가 확인). 최신 판: whitenoise 6.12.0은 Django 6.0 표기, django-storages 1.14.6은 Django 5.1까지(6.x 없음), dj-database-url 3.1.2는 Django 6 표기 | 운영 배포(keep에는 없음) | 문서 확인(실제 설치·실행은 추측) |
| 9 | 코드 | `wagtail.core` 임포트와 앱 등록이 Wagtail 5.0에서 제거됐다(`wagtail`로 이동, 자동 변환 도구 `wagtail updatemodulepaths`) | `base/blocks.py:3` · `base/models.py:16-17` · `blog/models.py:14-15` · `breads/models.py:10-11` · `locations/models.py:9,11` · `search/views.py:5` · `navigation_tags.py:3` · `load_initial_data.py:8` · `urls.py:9` · `settings/base.py:60` · Wagtail 3.0 · 5.0 노트 | 전체(앱이 안 뜬다) | 확인 |
| 10 | 코드 | `wagtail.admin.edit_handlers` · `wagtail.images.edit_handlers` · `wagtail.snippets.edit_handlers` 모듈과 `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel`이 5.0에서 제거됐다(`wagtail.admin.panels`의 `FieldPanel`로). `PageChooserPanel`은 `page_type`을 쓰지 않으면 `FieldPanel`로 | `base/models.py:8,19`(`StreamFieldPanel` 129 · 265 · 320 · 357, `ImageChooserPanel` 60 · 130 · 253 · 261 · 321 · 356, `PageChooserPanel` 257 · 269 · 273 · 277) · `blog/models.py:13,16,18`(38 · 82 · 83 · 156) · `breads/models.py:7,14`(127 · 128 · 174) · `locations/models.py:10,13`(123 · 169 · 170) · Wagtail 3.0 · 5.0 노트 | 전체(import 실패) | 확인 |
| 11 | 코드 | `StreamField`에 `use_json_field`가 없다. 5.0에서 필수가 됐고 6.0에서 효과가 없어졌다. 목표 판에서는 JSON 저장으로 바뀐다 | `base/models.py:124,174,306,350` · `blog/models.py:70` · `breads/models.py:101` · `locations/models.py:142` · Wagtail 3.0 · 5.0 · 6.0 노트 | 본문이 있는 화면 9 · 10 · 12 · 26, 데이터 25 | 확인 |
| 12 | 코드 | `wagtail.search.models.Query`는 6.0에서 `wagtail.contrib.search_promotions.models`로 옮겨졌다. `urls.py`가 이 뷰를 import해 오류가 나면 사이트 전체가 안 뜬다. 또한 8.1은 검색 관련 새 의존성 `modelsearch>=1.3.2`를 요구한다 | `search/views.py:6,38,41` · `urls.py:10` · `settings/base.py:44`(search_promotions는 이미 등록됨) · Wagtail 5.0 · 6.0 노트 · PyPI wagtail 8.1 `requires_dist` | 검색 14~17, 전체 | 확인(`modelsearch`가 검색 구조를 어떻게 바꾸는지는 추측) |
| 13 | 코드 | `wagtail.contrib.modeladmin`은 6.0에서 제거됐다(외부 패키지 `wagtail-modeladmin`). 최신 2.5.0은 `Wagtail>=7.0`을 요구하고 Wagtail 7 · 8과 Django 5.2 · 6.0 · 6.1을 표기한다. 설명에는 8.0까지만 있고 8.1은 없다. 시작 때 `wagtail_hooks.py`가 import된다 | `settings/base.py:57` · `base/wagtail_hooks.py:1-2,71-72` · Wagtail 6.0 노트 · https://pypi.org/pypi/wagtail-modeladmin/json | 앱 시작(관리 화면은 범위 밖) | 확인. 8.1 호환은 추측. 대체 방법은 판단 필요 |
| 14 | 코드 | `BASE_URL`은 5.0부터 인식되지 않는다(`WAGTAILADMIN_BASE_URL`). 알림 메일용이라 화면 기능에는 영향이 없다 | `settings/dev.py:8` · `settings/production.py:34` · Wagtail 3.0 · 5.0 노트 | 없음 | 확인 |
| 15 | 코드 | `USE_L10N`은 Django 5.0에서 제거됐다. 남겨 두면 설정만 무시될 가능성이 높다 | `settings/base.py:152` · Django 5.0 노트 | 낮음 | 문서 확인, 영향은 추측 |
| 16 | 코드 | `STATICFILES_STORAGE`와 `DEFAULT_FILE_STORAGE`는 Django 5.1에서 제거됐다(`STORAGES`로). 운영 설정에서만 쓴다 | `settings/production.py:92,101,110` · Django 5.1 노트 | 운영 정적 파일 | 확인 |
| 17 | 코드 | 운영 검색 백엔드 `elasticsearch5`는 Wagtail 6.0에서 제거됐다. 개발 설정은 `database` 백엔드라 영향이 없다 | `settings/production.py:54` · `settings/base.py:181` · Wagtail 6.0 노트 | 운영 검색 | 확인 |
| 18 | 코드 | 문의 폼 `AbstractEmailForm`은 3.0부터 `to_address` · `from_address`를 검증한다(동작 변경). 현재 값은 `us@example.com` · `you@example.com`이다 | `base/models.py:342,362` · Wagtail 3.0 노트 · 문의 폼 응답 | 문의 18~20 | 문서 확인, 영향 낮음 |
| 19 | 코드 | 블로그 태그 주소는 `RoutablePageMixin`의 `@route`로 만든다. 4.0에서 `path`/`re_path`가 추가됐고 `route`는 `re_path`로 이어진다 | `blog/models.py:181-191` · Wagtail 4.0 노트 | 블로그 5~8 | 문서 확인, 영향은 추측 |
| 20 | 코드 | 검색은 `database` 백엔드에서 모델별 `.search()`로 한다. 3.x~8 사이에 색인과 질의 방식이 바뀌면 keep 14~17의 결과가 달라질 수 있다 | `search/views.py:26-32` · `settings/base.py:179-183` | 검색 14~17 | 추측 |
| 21 | 코드 | 영업 상태(`is_open`)는 시각 없는 `datetime.now()`를 쓴다. 올리기와는 무관하지만 테스트에서 시각을 고정해야 한다 | `locations/models.py:185` | 매장 13 | 확인 |
| 22 | 코드 | 외부 연동 API는 `wagtail.api.v2`를 쓴다. 8.1에서는 그대로 지원되고 8.2부터 경고, 9.0에서 제거 예정이다. 8.1은 `django-ninja`와 `pydantic`을 새로 요구한다 | `settings/base.py:55` · `api.py:13-15` · Wagtail 8.1 노트 · PyPI wagtail 8.1 | API 21~24 | 문서 확인, 응답 내용 변화는 추측 |
| 23 | 템플릿 | 문의 폼은 필드를 하나씩 돌려 그린다. Django 5.0에서 기본 폼 렌더가 div 기반으로 바뀌었다는 문서가 있다(서브에이전트가 "verify" 표시). 이 템플릿은 `{% for field in form %}`로 직접 그려서 영향이 작을 수 있다 | `templates/base/form_page.html:27-51` · Django 5.0 노트 | 문의 18~20 | 추측 |
| 24 | 템플릿 | Wagtail 태그 라이브러리를 31개 템플릿에서 불러 쓴다. `{% image %}` 18곳, `{% pageurl %}` 12곳, `{% wagtailuserbar %}` 1곳(`base.html:1`), `{% fontawesome_css %}` 1곳(`head.html:31`)이다. 내가 읽은 Wagtail 3.0 · 4.0 · 5.0 · 5.2 · 6.0 · 7.0 · 8.0 · 8.1 노트에 `wagtailcore_tags` · `wagtailimages_tags` · `richtext`의 제거 항목은 없었다. `staticfiles` 태그는 쓰지 않는다 | `templates/` 31개 파일의 `{% load %}`(예: `base/form_page.html:2` · `base/home_page.html:2` · `base.html:1,41` · `breads/bread_page.html:2` · `includes/head.html:1,30`) · grep 집계 | 전체 화면 | 노트에 없음을 확인, 실제 동작은 추측 |
| 25 | 템플릿 | 푸터 아이콘은 FontAwesome 4 클래스(`fa fa-github`)를 쓰고, 글꼴은 6번 패키지에 의존한다 | `templates/includes/footer.html:9-18` · `templates/includes/head.html:30-31` | 푸터 27 | 확인 |
| 26 | 프런트 | jQuery 1.12.4와 bootstrap.js 3.3.7을 직접 싣는다. 판을 올리는 데 필수는 아니지만 지원이 끝난 JS이고, ☰ 메뉴가 `data-toggle="collapse"`로 여기에 의존한다. 교체하면 ☰ 동작이 바뀐다 | `templates/base.html:42-43` · `templates/includes/header.html:8,23` · `templates/includes/head.html:27` · `static/js/jquery-1.12.4.min.js` · `static/js/bootstrap.min.js` | 메뉴 3 | 확인(필수 여부는 추측) |
| 27 | 프런트 | IE8용 `html5shiv`와 `respond`를 조건부로 싣는다. 올리기를 막지는 않는다 | `templates/includes/head.html:46-47` | 없음 | 확인 |
| 28 | 데이터 | `StreamField`가 텍스트로 저장돼 있어 JSON 저장으로 바뀐다(11번 변경). DB의 `breads_breadpage.body` 열 형은 `text`이다. SQLite JSON1은 문제없다(`json_valid` 응답, SQLite 3.53.1) | `bakerydemodb`(읽기 전용 조회) · Wagtail 3.0 노트 | 데이터 25, 본문 화면 | 확인(변환 성공 여부는 추측) |
| 29 | 데이터 | `PageRevision`이 4.0에서 일반 `Revision` 모델로 바뀌어 리비전 이관이 필요하지만, **이 DB의 `wagtailcore_pagerevision`은 0건이라 이관할 데이터가 없다.** 다만 한 번에 올리면 중간 판의 이관 단계를 건너뛴다. 공식 지침은 한 판씩 올리기다 | `bakerydemodb`(읽기 전용 조회: 리비전 0건) · Wagtail 4.0 노트 · 「Upgrading Wagtail」 | 데이터 25 | 확인(한 번에 올릴 때의 결과는 추측) |
| 30 | 데이터 | 기존 마이그레이션 16개 중 8개가 `wagtail.core.*`를 쓴다: `base/migrations/0001_initial.py` · `0002_auto_20170329_0055.py`, `blog/migrations/0001_initial.py` · `0003_auto_20170329_0055.py`, `breads/migrations/0001_initial.py` · `0003_auto_20170329_0055.py`, `locations/migrations/0001_initial.py` · `0003_auto_20170329_0055.py`. 9번 변경으로 import가 깨지면 마이그레이션도 실행되지 않는다. 자동 변환 도구가 마이그레이션까지 고치는지는 확인하지 못했다 | `bakerydemo/*/migrations/`(grep으로 파일 8개 확인) | 데이터 25, 전체 | 확인(변환 도구의 범위는 추측) |
| 31 | 데이터 | 검색 색인은 마이그레이션이 아니라 명령으로 만든다(`update_index`). 현재 DB에는 색인 항목 `wagtailsearch_indexentry` 72건이 있다. 올린 뒤 색인을 다시 만들지 않으면 검색 결과가 달라질 수 있다 | `load_initial_data.py:42`(`call_command('update_index')`) · `settings/base.py:179-183` · `bakerydemodb`(읽기 전용 조회: 색인 72건) | 검색 14~17 | 확인(재색인 필요 여부는 추측) |
| 32 | 데이터 | 초기 데이터 적재 파일 `bakerydemo.json`이 `loaddata`로 들어간다. 파일에는 `wagtailcore.page` 31건 · `grouppagepermission` 6 · `collection` 4 · `site` 1이 있다. 올린 뒤 이 파일로 DB를 다시 만들 때 모델이 바뀌어 깨질 수 있다 | `bakerydemo/base/fixtures/bakerydemo.json` · `base/management/commands/load_initial_data.py:27-28,41` | 데이터 25 | 파일 내용은 확인, 깨지는지는 추측 |
| 33 | 패키지 | `django-dotenv==1.4.1`(`base.txt:2`)은 최신 1.4.2가 2017-12-11에 나온 뒤 릴리스가 없고, `requires_python` 표기가 없다. 설치본에서 `.env` 파일이 없다는 경고만 났다. 3.12 · Django 6 호환은 확인하지 못했다 | `base.txt:2` · 서버 stderr(`dotenv.py:56` 경고) · https://pypi.org/pypi/django-dotenv/json | 앱 시작 | 추측 |

## 내 체크리스트(`keep.md`) 기능별 위험

| keep | 위험 | 연결된 줄 |
|---|---|---|
| 1~2 메뉴 | **높음**: 앱이 시작하지 못하면 모두 안 열린다 | 9, 10, 12, 13 |
| 3 ☰ 메뉴 | **중간**: 판 올리기가 아니라 JS 교체 여부에 달렸다. 가장 먼저 눈으로 봐야 한다 | 26 |
| 4~8 블로그 | **중간**: 정렬과 태그 거르기 코드는 단순하지만 taggit가 2.1.0에서 5.0 이상으로 바뀌고 라우트가 바뀐다 | 5, 19 |
| 9~10 빵 | **낮음~중간**: 필드는 단순하고 본문 `StreamField`가 JSON으로 바뀐다 | 11, 28 |
| 11~13 매장 | **낮음**: 코드가 단순하다. 영업 상태는 시각 고정이 필요하다 | 21 |
| 14~17 검색 | **높음**: `Query` 이동과 색인, 질의 방식이 바뀌고 `modelsearch`가 새로 들어온다. 매장은 제목으로 찾는 원본 동작을 지켜야 한다 | 12, 20, 31 |
| 18~20 문의 | **중간**: 폼 렌더와 주소 검증이 바뀔 수 있다 | 18, 23 |
| 21~24 API | **중간**: v2는 유지되지만 응답 항목과 URL 값이 달라질 수 있다 | 5, 22 |
| 25 데이터 | **높음**: `StreamField` JSON 변환과 마이그레이션 import. 리비전은 0건이라 이관 부담이 없다 | 11, 28, 29, 30 |
| 26 홈 섹션 | **낮음~중간**: `PageChooserPanel` 교체와 본문 변환 | 10, 11 |
| 27 푸터 | **중간**: FontAwesome 패키지가 2020년 이후 릴리스가 없다 | 6, 25 |
| 28 sitemap | **중간**: `WAGTAIL_I18N_ENABLED = True`(`settings/base.py:189`)라서 8.1에서 sitemap이 모든 언어 페이지와 대체 링크를 담는다. XML 내용이 달라질 수 있다 | Wagtail 8.1 노트 |

## 직접 확인하지 못한 것 (추측으로 남긴 것)
- Wagtail 8.1에서 `wagtailfontawesome` 최신 1.2.1, `wagtail-modeladmin` 2.5.0, `django-dotenv`가 실제로 도는지
- `modelsearch` 도입이 이 저장소의 검색(`search/views.py`)에 미치는 영향
- `wagtail updatemodulepaths`가 마이그레이션 파일까지 고치는지
- Pillow 9.5.0의 Windows 외 OS용 cp312 파일 유무(PyPI 파일 목록의 일부만 읽음)
- 한 번에 2.16에서 8.1로 올릴 때 중간 판의 데이터 이관이 필요한지
- 서브에이전트가 "verify"로 표시한 Django 4.1 · 5.0 폼 렌더링 항목
