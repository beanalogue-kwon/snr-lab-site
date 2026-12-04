"""Our Story — timeline of the lab, newest first.

2026 entries come from the Naver blog (see story_blog.json and _src/sync_blog.py);
the 2025 → 2023 entries below are curated by hand with the archived photos.
"""

import json
from pathlib import Path

EN = {
    "title": "Our Story — S&R Lab",
    "description": "Conferences, awards and camps of S&R Lab, Dong-eui University — ISAMS, ICMART, "
    "JSOM and the EBM camps since 2023.",
    "heading": "Our Story",
    "eyebrow": "Since 2023",
    "lede": "Conferences, awards and camps since 2023 — where the lab met the field.",
    "hero_image": 2,
    "hero_caption": "S&R Lab at BPEX, Busan",
    "years": [
        {"year": "2025", "items": [
            {"month": "2025.10.",
             "text": "Student researcher Jeonggwan Yu's presentation at the ISAMS 2025 conference "
                     "in Busan.",
             "title": "A Two-Step Needle Counting System Using Vibration and Magnetic Alignment",
             "awarded": True, "images": [4, 3]},
            {"month": "2025.09.",
             "text": "Prof Kwon's presentation at the Seoul Korean Medicine Association in Seoul.",
             "title": "Multidisciplinary research and the role of Korean medicine doctors in the AI "
                      "era", "images": []},
            {"month": "2025.09.",
             "text": "With prof. Eunsik Kim from Windsor University, for collaborative research in "
                     "Republic of Korea.", "images": [5]},
            {"month": "2025.09.",
             "text": "Prof Kwon's presentation at the U-BDIA Festival & Tech Transfer Fair in Busan.",
             "title": "AI-based Korean Medicine Music Therapy: Development and Therapeutic "
                      "Applications", "images": [6]},
            {"month": "2025.06.",
             "text": "Prof Kwon's presentation at the JSOM 2025 conference in Japan.",
             "title": "Results of the Korean Medicine Dementia Prevention Project for the Elderly, "
                      "implemented in Busan", "images": [7]},
            {"month": "2025.02.",
             "text": "EBM & Digital Healthcare Camp for student researchers.", "images": [8]},
        ]},
        {"year": "2024", "items": [
            {"month": "2024.09.",
             "text": "With student researchers and Professor Seo at the ICMART 2024 conference in "
                     "Jeju.", "images": [9]},
            {"month": "2024.09.",
             "text": "Student researcher Ji-Won Lee's presentation at the ICMART 2024 conference in "
                     "Jeju.", "title": "The Fusion of Korean Medicine and Artificial Intelligence",
             "images": [10]},
            {"month": "2024.09.",
             "text": "Public hearing held on \u201cSouth Korea's High Suicide Rate and the Role of "
                     "Korean Medicine Doctors.\u201d", "images": [11]},
            {"month": "2024.01.",
             "text": "Clinical Research Methodology & EBM Camp for student researchers.",
             "images": [12]},
        ]},
        {"year": "2023", "items": [
            {"month": "2023.10.",
             "text": "Student researcher Ji-Won Lee's presentation at the ISAMS 2023 conference in "
                     "Jeju.",
             "title": "Korean medicine psychotherapy and traditional Chinese medicine psychotherapy "
                      "for anxiety", "images": [13]},
            {"month": "2023.10.",
             "text": "Student researcher Jung-Gyung Lee's presentation at the ISAMS 2023 conference "
                     "in Jeju.",
             "title": "Patient status of natural products for sleep improvement", "images": [14]},
            {"month": "2023.10.",
             "text": "Student researcher Sung-Hyun Kang's presentation at the ISAMS 2023 conference "
                     "in Jeju.",
             "title": "Suicidal use of East Asian Traditional Herbal medicine",
             "awarded": True, "images": [17, 16]},
            {"month": "2023.10.",
             "text": "Student researcher In-Jun Hwang's presentation at the ISAMS 2023 conference in "
                     "Jeju.",
             "title": "A Qualitative Study on the Factors of Satisfaction and Dissatisfaction of "
                      "Korean Medical College Students in Classes of Pre-Korean Medicine",
             "awarded": True, "images": [15]},
            {"month": "2023.10.",
             "text": "Student researcher Min-Ryeong Park's presentation at the ISAMS 2023 conference "
                     "in Jeju.",
             "title": "Analysis of registration information of RCT on suicide attempters: Based on "
                      "WHO-ICTRP", "awarded": True, "images": [20, 19]},
            {"month": "2023.10.",
             "text": "With student researchers: Ji-Won Lee, Jung-Gyung Lee, Sung-Hyun Kang, In-Jun "
                     "Hwang, and Min-Ryeong Park.", "images": [18]},
            {"month": "2023.09.",
             "text": "With student researchers, Professor Kim, and Professor Seo.", "images": [21]},
            {"month": "2023.01.",
             "text": "Clinical Research Methodology & EBM Camp for student researchers.",
             "images": [22]},
        ]},
    ],
    "awarded_label": "Awarded for the presentation",
    "blog_link": "Full post on the blog",
}

KO = {
    "title": "우리 이야기 — S&R Lab",
    "description": "동의대학교 S&R Lab의 학술대회·수상·캠프 기록. 2023년부터 ISAMS·ICMART·JSOM.",
    "heading": "우리 이야기",
    "eyebrow": "2023년부터",
    "lede": "2023년부터 이어온 학술대회, 수상, 캠프의 기록.",
    "hero_image": 2,
    "hero_caption": "부산 BPEX에서, S&R Lab",
    "years": [
        {"year": "2025", "items": [
            {"month": "2025.10.",
             "text": "학생연구자 유정관의 부산 ISAMS 2025 학술대회 발표.",
             "title": "진동과 자기 정렬을 이용한 2단계 침 계수 시스템",
             "awarded": True, "images": [4, 3]},
            {"month": "2025.09.",
             "text": "권찬영 교수의 서울 대한한의학회 발표.",
             "title": "AI 시대의 다학제 연구와 한의사의 역할", "images": []},
            {"month": "2025.09.",
             "text": "윈저대학교 김은식 교수와 국내 공동연구를 위한 자리.", "images": [5]},
            {"month": "2025.09.",
             "text": "권찬영 교수의 부산 U-BDIA 페스티벌 & 기술이전 설명회 발표.",
             "title": "AI 기반 한의 음악치료: 개발과 치료적 적용", "images": [6]},
            {"month": "2025.06.",
             "text": "권찬영 교수의 일본 JSOM 2025 학술대회 발표.",
             "title": "부산에서 시행한 노인 대상 한의 치매예방 사업의 결과", "images": [7]},
            {"month": "2025.02.",
             "text": "학생연구자를 위한 EBM & 디지털 헬스케어 캠프.", "images": [8]},
        ]},
        {"year": "2024", "items": [
            {"month": "2024.09.",
             "text": "학생연구자들과 서 교수님이 함께한 제주 ICMART 2024 학술대회.", "images": [9]},
            {"month": "2024.09.",
             "text": "학생연구자 이지원의 제주 ICMART 2024 발표.",
             "title": "한의학과 인공지능의 융합", "images": [10]},
            {"month": "2024.09.",
             "text": "\u2018한국의 높은 자살률과 한의사의 역할\u2019 공청회 개최.", "images": [11]},
            {"month": "2024.01.",
             "text": "학생연구자를 위한 임상연구 방법론 & EBM 캠프.", "images": [12]},
        ]},
        {"year": "2023", "items": [
            {"month": "2023.10.",
             "text": "학생연구자 이지원의 제주 ISAMS 2023 발표.",
             "title": "불안에 대한 한의 정신요법과 중의 정신요법", "images": [13]},
            {"month": "2023.10.",
             "text": "학생연구자 이정경의 제주 ISAMS 2023 발표.",
             "title": "수면 개선 천연물의 환자 사용 현황", "images": [14]},
            {"month": "2023.10.",
             "text": "학생연구자 강성현의 제주 ISAMS 2023 발표.",
             "title": "동아시아 전통 본초의 자살 관련 사용",
             "awarded": True, "images": [17, 16]},
            {"month": "2023.10.",
             "text": "학생연구자 황인준의 제주 ISAMS 2023 발표.",
             "title": "예과 수업에 대한 한의과대학생의 만족·불만족 요인에 관한 질적 연구",
             "awarded": True, "images": [15]},
            {"month": "2023.10.",
             "text": "학생연구자 박민령의 제주 ISAMS 2023 발표.",
             "title": "자살 시도자 대상 무작위대조시험 등록정보 분석: WHO-ICTRP 기반",
             "awarded": True, "images": [20, 19]},
            {"month": "2023.10.",
             "text": "학생연구자 이지원, 이정경, 강성현, 황인준, 박민령과 함께.", "images": [18]},
            {"month": "2023.09.",
             "text": "학생연구자들, 김 교수님, 서 교수님과 함께.", "images": [21]},
            {"month": "2023.01.",
             "text": "학생연구자를 위한 임상연구 방법론 & EBM 캠프.", "images": [22]},
        ]},
    ],
    "awarded_label": "발표상 수상",
    "blog_link": "블로그 원문 보기",
}


# ---------------------------------------------------------------- blog ----
BLOG_JSON = Path(__file__).resolve().parent / "story_blog.json"


def _blog_years(lang: str) -> list[dict]:
    """Timeline groups built from the curated blog entries, newest year first.

    A post lands here only after a human chose its photo; entries whose photo
    is still missing stay in ``pending`` and are never rendered.
    """
    if not BLOG_JSON.exists():
        return []
    data = json.loads(BLOG_JSON.read_text(encoding="utf-8"))
    groups: dict[str, list[dict]] = {}
    for entry in data.get("entries", []):
        if entry.get("state") != "live" or not entry.get("images"):
            continue
        item = {
            "month": entry["month"],
            "text": entry["text"][lang],
            "images": entry["images"],
            "url": entry.get("url", ""),
        }
        if entry.get("title", {}).get(lang):
            item["title"] = entry["title"][lang]
        groups.setdefault(entry["month"][:4], []).append(item)
    return [{"year": y, "items": rows} for y, rows in sorted(groups.items(), reverse=True)]


for _lang, _page in (("en", EN), ("ko", KO)):
    for _group in reversed(_blog_years(_lang)):
        _page["years"].insert(0, _group)
