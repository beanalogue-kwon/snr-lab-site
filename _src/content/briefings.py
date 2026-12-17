"""Research trends & notices — the lab's briefing board.

The board itself is data-driven: `data/briefings.json` at the repository root is
read by `js/site.js` and rendered in the browser (category filter, title/summary
search, 10 entries per page, expandable detail). The file is written by the
collection run that calls 모두의 AI (`bin/modu ieum` / `adot`); each entry keeps
its public source URL and date so nothing on the page is unsourced.

This module holds only the page copy for the two languages.
"""

EN = {
    "title": "Research trends & notices — S&R Lab",
    "description": "A running board of Korean medicine mental health, sleep and dementia news, "
    "digital health and care-robot developments, and government research funding notices, "
    "each entry linked to its public source.",
    "eyebrow": "Briefings",
    "heading": "Research trends & notices",
    "lede": "What the lab is watching, in one place: Korean medicine mental health, sleep and "
    "dementia; digital health and care robots; and government research funding notices. "
    "Summaries are drawn from public sources and every entry links to the original.",
    "search_label": "Search",
    "search_placeholder": "Search titles and summaries",
    "cats_label": "Category",
    "cat_all": "All",
    "cat_mental": "Korean medicine mental health · sleep · dementia",
    "cat_digital": "Digital health · care robots",
    "cat_policy": "Policy · funding notices",
    "status": "{shown} of {total} entries",
    "points": "Key points",
    "detail": "Details",
    "source": "Source",
    "origin": "Open the original",
    "empty": "Nothing matches this search.",
    "prev": "Previous",
    "next": "Next",
    "page_label": "Page",
    "note": "Summarised by 모두의 AI (KT 이음큐브 · SKT 에이닷올) from public sources; "
    "last collected {date}. Read the original before citing it.",
}

KO = {
    "title": "연구 동향 · 공고 — S&R Lab",
    "description": "한의 정신건강·수면·치매, 디지털 헬스·돌봄로봇, 정부 연구과제 공고를 모은 "
    "연구실 브리핑 게시판. 모든 항목에 공개 출처와 원문 링크가 붙습니다.",
    "eyebrow": "모두의 AI 브리핑",
    "heading": "연구 동향 · 공고",
    "lede": "연구실이 지켜보는 소식을 한자리에 모았습니다. 한의 정신건강·수면·치매, 디지털 "
    "헬스·돌봄로봇, 정부 연구과제 공고를 공개 출처로 정리하고 항목마다 원문 링크를 답니다.",
    "search_label": "검색",
    "search_placeholder": "제목·요약 검색",
    "cats_label": "분류",
    "cat_all": "전체",
    "cat_mental": "한의정신·수면/치매",
    "cat_digital": "디지털헬스·돌봄로봇",
    "cat_policy": "정책·과제 공고",
    "status": "전체 {total}건 중 {shown}건",
    "points": "핵심 포인트",
    "detail": "자세히 보기",
    "source": "출처",
    "origin": "원문 보기",
    "empty": "조건에 맞는 항목이 없습니다.",
    "prev": "이전",
    "next": "다음",
    "page_label": "페이지",
    "note": "요약은 모두의 AI(KT 이음큐브 · SKT 에이닷올)가 공개 출처를 바탕으로 작성했으며, "
    "마지막 수집은 {date}입니다. 인용 전에 원문을 확인하세요.",
}
