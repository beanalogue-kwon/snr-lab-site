"""Assembles page definitions for the builder."""
from . import briefings, home, people, press, projects, site, story

PAPERS = {
    "en": {
        "title": "Researches — S&R Lab",
        "description": "Publications of S&R Lab: {paper_count} peer-reviewed papers with search, filters and "
        "one-minute video summaries.",
        "heading": "Researches",
        "eyebrow": "Publications",
        "lede": "Every paper from the lab, updated daily — search, filter by index and role, and "
        "watch the one-minute summaries.",
        "stats_note": "Counted from the lab's publication database.",
        "open_app": "Open the publications app",
        "recent_note": "The full database lives in the publications app — papers.beanalogue.com.",
        "cta_title": "Looking for one paper?",
        "cta_before": "The app has all ",
        "cta_after": " records with abstracts, DOI links, index type and video summaries.",
    },
    "ko": {
        "title": "연구 — S&R Lab",
        "description": "S&R Lab의 논문 {paper_count}편. 검색·필터·1분 해설 영상까지.",
        "heading": "연구",
        "eyebrow": "논문",
        "lede": "연구실의 모든 논문을 매일 갱신해 보여 드립니다. 검색하고, 색인과 역할로 걸러 보고, "
        "1분 해설 영상까지 확인하세요.",
        "stats_note": "연구실 논문 데이터베이스 기준 집계입니다.",
        "open_app": "논문 앱 열기",
        "recent_note": "전체 목록은 논문 앱(papers.beanalogue.com)에 있습니다.",
        "cta_title": "특정 논문을 찾고 계신가요?",
        "cta_before": "앱에서 초록, DOI, 색인 구분, 해설 영상까지 ",
        "cta_after": "편 전체를 볼 수 있습니다.",
    },
}

CONTACT = {
    "en": {
        "title": "Contact & collaboration — S&R Lab",
        "description": "Contact S&R Lab at Dong-eui University: beanalogue@deu.ac.kr, 62 Yangjeong-ro, "
        "Busanjin-gu, Busan.",
        "heading": "Contact & collaboration",
        "eyebrow": "Contact",
        "lede": "For research collaboration, student supervision or a question about our work, write "
        "to us — we read every message.",
        "affiliation": "Stress & Resilience Lab · College of Korean Medicine, Dong-eui University",
        "hours_note": "Hwabyung & Stress Center, Dong-eui Medical Center — weekdays.",
        "form_note": "Email is the fastest route; the map link opens the hospital gate.",
    },
    "ko": {
        "title": "연락 및 협력 — S&R Lab",
        "description": "동의대학교 S&R Lab 연락처. beanalogue@deu.ac.kr, 부산광역시 부산진구 양정로 62.",
        "heading": "연락 및 협력",
        "eyebrow": "연락처",
        "lede": "공동연구, 학생 지도, 또는 연구에 대한 문의는 메일로 보내 주세요. 모든 메일에 "
        "답장합니다.",
        "affiliation": "동의대학교 한의과대학 스트레스·회복탄력성 연구실",
        "hours_note": "화병스트레스센터(동의의료원) — 평일",
        "form_note": "가장 빠른 방법은 이메일입니다. 지도 링크로 병원 정문을 확인할 수 있습니다.",
    },
}

PAGES = [
    {"key": "home", "path": "/", "template": "home.html",
     "title": {"en": home.EN["title"], "ko": home.KO["title"]},
     "description": {"en": home.EN["description"], "ko": home.KO["description"]},
     "en": home.EN, "ko": home.KO},
    {"key": "projects", "path": "/projects/", "template": "projects.html",
     "title": {"en": projects.EN["title"], "ko": projects.KO["title"]},
     "description": {"en": projects.EN["description"], "ko": projects.KO["description"]},
     "en": projects.EN, "ko": projects.KO},
    {"key": "papers", "path": "/papers/", "template": "papers.html",
     "title": {"en": PAPERS["en"]["title"], "ko": PAPERS["ko"]["title"]},
     "description": {"en": PAPERS["en"]["description"], "ko": PAPERS["ko"]["description"]},
     "en": PAPERS["en"], "ko": PAPERS["ko"]},
    {"key": "briefings", "path": "/briefings/", "template": "briefings.html",
     "title": {"en": briefings.EN["title"], "ko": briefings.KO["title"]},
     "description": {"en": briefings.EN["description"], "ko": briefings.KO["description"]},
     "en": briefings.EN, "ko": briefings.KO},
    {"key": "professor", "path": "/professor/", "template": "professor.html",
     "title": {"en": people.PROFESSOR["en"]["title"], "ko": people.PROFESSOR["ko"]["title"]},
     "description": {"en": people.PROFESSOR["en"]["description"],
                     "ko": people.PROFESSOR["ko"]["description"]},
     "en": {**people.PROFESSOR["en"], "director": people.DIRECTOR_PROJECTS["en"]},
     "ko": {**people.PROFESSOR["ko"], "director": people.DIRECTOR_PROJECTS["ko"]}},
    {"key": "story", "path": "/story/", "template": "story.html",
     "title": {"en": story.EN["title"], "ko": story.KO["title"]},
     "description": {"en": story.EN["description"], "ko": story.KO["description"]},
     "en": {**story.EN, "press": press.EN}, "ko": {**story.KO, "press": press.KO}},
    {"key": "team", "path": "/team/", "template": "team.html",
     "title": {"en": people.TEAM["en"]["title"], "ko": people.TEAM["ko"]["title"]},
     "description": {"en": people.TEAM["en"]["description"], "ko": people.TEAM["ko"]["description"]},
     "en": people.TEAM["en"], "ko": people.TEAM["ko"]},
    {"key": "contact", "path": "/contact/", "template": "contact.html",
     "title": {"en": CONTACT["en"]["title"], "ko": CONTACT["ko"]["title"]},
     "description": {"en": CONTACT["en"]["description"], "ko": CONTACT["ko"]["description"]},
     "en": CONTACT["en"], "ko": CONTACT["ko"]},
]

SITE = site.SITE
NAV = site.NAV
UI = site.UI
