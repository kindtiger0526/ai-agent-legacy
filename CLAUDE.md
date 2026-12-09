# bakerydemo 현행화 — Wagtail 2.16 · Django 4.0 · Python 3.10 → Wagtail 8.1 · Django 6 · Python 3.12

2022-04-11 원본(태그 `legacy-start`)을 목표 판으로 올린다. 유저가 쓰는 기능은 그대로 둔다.

## 목표

- 목표: Wagtail 8.1 · Django 6 · Python 3.12
- 지킬 기능: `notes/request.md` 대로(관리 화면 `/admin/`은 범위 밖)
- 풀 문제: `notes/problems.md`

## 실행 환경

가상환경을 활성화하지 않고 가상환경의 Python을 직접 부른다. 명령은 이 저장소 맨 위(`manage.py`가 있는 폴더)에서 실행한다.

| OS · 셸 | 앱 Python |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe` |
| Windows Git Bash | `.venv/Scripts/python.exe` |

- 아래 명령은 Windows PowerShell 표기다. 다른 셸에서는 위 표대로 Python과 경로 구분만 바꾼다.
- 서버: `.\.venv\Scripts\python.exe manage.py runserver 8040`
- 테스트: `.\.venv\Scripts\python.exe manage.py test`
- 답과 보고는 한국어로 쓴다.

## 폴더

폴더마다 Claude의 권한이다.

| 폴더 | 역할 | Claude 권한 |
|---|---|---|
| `notes/` | 메모: 요청 · 지킬 기능 · 차이 분석 · 문제 기록 | 묻지 않고 쓴다 |
| `tests/expected/` | 테스트의 기대값 | 고치지 않는다 |
| `harness/` | 검증 기준(`CONTRACT.md`) | 기준점 커밋 뒤에는 고치지 않는다 |
| `tests/` | 기능 고정 테스트 | 기준점 커밋 뒤에는 고치지 않는다 |
| `.venv/` | 원본 가상환경 | 고치지 않는다 |
| `bakerydemodb` | 실제 DB | 올리는 단계 전까지 바꾸지 않는다 |
| `requirements/` | 의존성 목록 | 고칠 때마다 묻는다 |
| `.claude/` | 스킬 · 권한 설정 | 고칠 때마다 묻는다 |

## 공통 규칙

- 목표 판으로 **한 번에** 올린다.
- 테스트가 실패하면 테스트와 기대값은 두고 멈춘다. 원인을 알리고 사람의 판단을 기다린다.
- 커밋과 태그는 내가 한다. 요청받지 않으면 `git commit` · `git tag`를 하지 않는다.

## 보고 형식

1. 결론 한 줄
2. 표 하나: 구분 | 항목 | 결과 | 근거(파일:줄 또는 명령 출력)
3. 내가 판단할 것

- 직접 확인하지 못한 것은 「추측」이라고 쓴다.
