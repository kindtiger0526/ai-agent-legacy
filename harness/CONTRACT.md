# 검증 기준 — bakerydemo를 Wagtail 8.1 · Django 6 · Python 3.12로 올린다

- 검증 기준 = 올리기 전후에 바뀌면 안 되는 기능(기능 중심 테스트)과, 「됐다」고 말하는 기준(완료 기준)과, 고쳐도 되는 곳의 경계(변경 범위)를 한 장에 적은 것이다.
- 요청: `notes/request.md` · 지킬 기능 값: `notes/keep.md` · 막는 것: `notes/gap.md` · 풀 문제: `notes/problems.md`(P1~P11)
- 테스트가 「맞다」고 볼 값은 **2022년 원본이 실제로 낸 출력**이다(원본 `.venv`, 태그 `legacy-start`). 업무 규칙으로 계산한 값이 아니다. 원본의 버그도 그대로 지키고, 버그는 표시만 한다.
- 이 문서는 베이스라인 커밋 뒤에는 고치지 않는다.

| 이 문서의 절 | 채우는 때 | 채우는 사람 |
|---|---|---|
| 목표 · 유지할 기능 · 완료 기준 · 변경 범위 · 하지 말 것 | 3부(검증 기준) | Claude가 쓰고 내가 읽고 확정 |
| 유지할 기능 표의 「테스트」 칸 | 4부 기능 고정 | Claude(내가 쓰기 확인 창에서 확인) |

## 목표

- Wagtail 2.16 → **8.1**, Django 4.0 → **6.0**, Python 3.10 → **3.12**
- 유저가 쓰는 화면과 외부 연동 API는 그대로다. 관리 화면(`/admin/`)은 범위 밖이다.
- 목표 판으로 **한 번에** 올린다. 새 가상환경 `.venv312`에 설치하고, 원본 `.venv`는 그대로 둔다.

## 유지할 기능

한 줄의 값(원본이 낸 출력)은 `notes/keep.md`에 있다. 줄이 곧 테스트 하나다.

| 번호 | 지킬 기능 (사람이 읽는 이름) | keep.md 줄 | 테스트 (4부에서 채운다) |
|---|---|---|---|
| K1 | 홈과 위 메뉴로 모든 화면에 간다 | 1~2 | |
| K2 | 좁은 화면에서 ☰ 단추로 메뉴가 열린다 — 서버 응답으로는 단추 마크업까지만 확인된다. 열림은 브라우저에서 눈으로 본다 | 3 | (브라우저 확인) |
| K3 | 블로그 글이 최신 게시일 순서로 나오고, 태그를 누르면 그 태그의 글만 남는다. 없는 태그는 `/blog/`로 돌아간다 | 4~8 | |
| K4 | 빵마다 원산지와 종류가 보인다 | 9~10 | |
| K5 | 매장의 영업시간과 영업 상태 문구가 보인다(시각 고정) | 11~13 | |
| K6 | 검색하면 맞는 글 · 빵 · 매장이 나온다. 매장은 화면 제목으로 찾는다 | 14~17 | |
| K7 | 문의를 보내면 감사 화면이 뜨고, 빈 값이면 오류가 보인다 | 18~20 | |
| K8 | 외부 연동 API의 항목 이름과 값이 그대로다(`pages` · `images` · `documents`) | 21~24 | |
| K9 | DB의 페이지와 이미지가 그대로다 | 25 | |
| K10 | 홈 대표 섹션, 푸터, 갤러리 · 소개 · sitemap이 그대로다 | 26~28 | |

## 완료 기준

「됐다」는 아래 명령의 출력으로만 말한다. 출력의 요약 줄을 그대로 옮기고, 확인하지 못한 것은 「추측」이라고 쓴다. 명령은 PowerShell 표기이고 새 가상환경 `.venv312`로 돌린다.

| 완료 조건 | 명령 | 기대하는 결과 |
|---|---|---|
| 목표 판으로 돈다 | `.\.venv312\Scripts\python.exe -m pip show wagtail django` | Wagtail 8.1 · Django 6.x |
| | `.\.venv312\Scripts\python.exe --version` | Python 3.12.x |
| | `.\.venv312\Scripts\python.exe -m pip check` | 충돌 없음 |
| 유저 기능이 그대로다 | `.\.venv312\Scripts\python.exe manage.py test` | 모두 통과, 건너뛴 것 없음, 테스트 수가 기능 고정 때보다 줄지 않았다. **「Ran 0 tests … OK」는 통과가 아니다**(테스트가 없는 지금 원본에서 이 출력이 나온다) |
| 앱이 온전하다 | `.\.venv312\Scripts\python.exe manage.py check` | `System check identified no issues` |
| | `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` | `No changes detected` |
| 화면이 원본과 같다 | 새 서버(`runserver 8040`)에서 `notes/keep.md` 1~28을 다시 본다 | 같다(☰는 브라우저에서 눈으로) |
| API 응답과 DB 데이터가 그대로다 | 확인 명령은 4부에서 정한다 | 페이지 31(API 응답 30) · 이미지 37, API 항목 이름과 값이 올리기 전과 같다 |
| 기준점과 올린 결과가 커밋되어 있다 | `git log --oneline` · `git tag` · `git status` | 기준점 태그와 올린 커밋이 있고 남은 변경이 없다(커밋과 태그는 내가 한다) |

## 변경 범위

앱 코드 경로는 저장소 맨 위에서 `bakerydemo/`(앱 폴더) 안이다.

### 고쳐도 되는 파일

| 문제 | 파일 |
|---|---|
| P1 판 묶음 | `requirements/base.txt` |
| P2 모듈 이동 · 패널 · import | `bakerydemo/base/blocks.py` · `bakerydemo/base/models.py` · `bakerydemo/blog/models.py` · `bakerydemo/breads/models.py` · `bakerydemo/locations/models.py` · `bakerydemo/search/views.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/base/management/commands/load_initial_data.py` · `bakerydemo/urls.py` · `bakerydemo/settings/base.py` · 마이그레이션 8개(`bakerydemo/{base,blog,breads,locations}/migrations/`의 `wagtail.core`를 쓰는 파일) |
| P3 StreamField JSON | 위 모델 파일 넷과 새 마이그레이션 |
| P4 modeladmin | `bakerydemo/settings/base.py` · `bakerydemo/base/wagtail_hooks.py` · `requirements/base.txt` |
| P5 서드파티 | `requirements/base.txt` · `bakerydemo/urls.py` · `bakerydemo/settings/base.py` (FontAwesome을 직접 싣게 되면 `bakerydemo/templates/includes/head.html`) |
| P6 검색 | `bakerydemo/search/views.py` · `bakerydemo/settings/base.py` |
| P7 문의 폼 · P8 API · P9 블로그 태그 · P10 sitemap | 테스트가 깨질 때만, 원인에 직접 관련된 파일 하나씩(`bakerydemo/base/models.py` · `bakerydemo/templates/base/form_page.html` · `bakerydemo/api.py` · `bakerydemo/blog/models.py` · `bakerydemo/settings/base.py`) |
| P11 ☰ 메뉴 JS | 없음(이번에는 교체하지 않는다) |

### 고치지 않을 파일

- `tests/expected/` 전체와 기능 고정 뒤의 테스트(`tests/`)
- `harness/CONTRACT.md`(베이스라인 커밋 뒤), `notes/request.md`(원문)
- 원본 가상환경 `.venv/`, 태그 `legacy-start`
- 실제 DB `bakerydemodb`(올리는 단계 전까지. 올릴 때는 복사해 둔 뒤에 한다)
- `bakerydemo/base/fixtures/`(원본 예제 데이터)
- `bakerydemo/static/js/jquery-1.12.4.min.js` · `bakerydemo/static/js/bootstrap.min.js` · `bakerydemo/templates/includes/header.html`(P11: 교체하지 않는다)
- `bakerydemo/settings/production.py` · `requirements/production.txt`(운영 설정은 「올리지 않은 줄」이다)

## 하지 말 것

- 기준점 커밋 뒤에 테스트 · 기대값 · 이 검증 기준을 고치는 것
- 테스트가 실패했을 때 테스트나 기대값을 고쳐서 통과시키는 것
- 커밋과 태그(내가 한다)
