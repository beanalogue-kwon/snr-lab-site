#!/usr/bin/env python3
"""One-off seed for data/briefings.json (2026-12-17).

Every entry below was collected with `bin/modu adot` / `bin/modu ieum` and its
source URL opened and checked (HTTP 200 + matching title/date) before it was
written here. Korean summaries follow the 모두의 AI answer; English is a
translation of the same facts.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "data" / "briefings.json"

ITEMS = [
    {
        "id": "withees-maninblock-care-robot-2026-12-17",
        "date": "2026-12-17",
        "cat": "digital",
        "source": "전자신문",
        "url": "https://www.etnews.com/20261216000268",
        "title": {
            "ko": "위치스-맨인블록, AI 돌봄로봇 기반 실버 재활운동 서비스 개발 MOU",
            "en": "Withees and Man in Block to co-develop AI care-robot senior rehab service",
        },
        "summary": {
            "ko": "위치스와 맨인블록이 AI 4족보행 돌봄로봇과 맞춤형 운동 플랫폼을 결합한 실버 재활운동 서비스를 함께 개발하기로 했다. 위치스는 운동 프로그램 설계·분석을, 맨인블록은 로봇 주행·위급감지·음성대화를 맡는다. 요양병원에서 실증한 뒤 생활체육시설 등 지역사회로 확산하고, 운동 전·중·후 관리와 리포트를 제공할 계획이다.",
            "en": "Withees and Man in Block agreed to co-develop a senior rehabilitation service that pairs an AI quadruped care robot with a personalised exercise platform. Withees designs and analyses the exercise programme, while Man in Block handles robot navigation, emergency detection and voice interaction. After pilots in long-term care hospitals the service is to spread to community sports facilities, with reports covering the time before, during and after exercise.",
        },
        "points": {
            "ko": [
                "AI 4족보행 돌봄로봇과 맞춤형 운동 플랫폼을 결합한 실버 재활 서비스",
                "위치스는 운동 설계·분석, 맨인블록은 주행·위급감지·음성대화를 담당",
                "요양병원 실증 후 생활체육시설 등 지역사회로 확산, 운동 전후 리포트 제공",
            ],
            "en": [
                "Pairs an AI quadruped care robot with a personalised exercise platform",
                "Withees: exercise design and analysis; Man in Block: navigation, emergency detection, voice",
                "Pilot in long-term care hospitals, then community sports facilities with before/after reports",
            ],
        },
    },
    {
        "id": "jeju-care-farming-2026-12-16",
        "date": "2026-12-16",
        "cat": "mental",
        "source": "서울신문",
        "url": "https://www.seoul.co.kr/news/society/2026/12/16/20261216500099",
        "title": {
            "ko": "제주 치유농업, 지체장애인 우울 35%·치매노인 스트레스 3.3% 감소",
            "en": "Jeju care farming: depression down 35% for people with physical disabilities",
        },
        "summary": {
            "ko": "제주도가 국가 인증 치유농업시설을 10곳으로 늘렸다고 밝혔다. 지체장애인 대상 프로그램에서는 우울 척도가 35.4% 줄었고, 치매노인 프로그램에서는 스트레스 지수가 3.3% 낮아졌다. 제주도는 치유농업서비스 이용권(바우처) 도입과 관광 협력을 통해 이를 지역사회 돌봄 자원으로 키울 계획이다.",
            "en": "Jeju announced that its nationally certified care-farming facilities now number ten. In a programme for people with physical disabilities the depression score fell by 35.4%, and a programme for older adults with dementia lowered a stress index by 3.3%. The province plans to grow care farming into a community care resource through a care-farming voucher and tourism partnerships.",
        },
        "points": {
            "ko": [
                "국가 인증 치유농업시설이 제주 10곳으로 확대",
                "지체장애인 프로그램 우울 척도 35.4% 감소, 치매노인 프로그램 스트레스 지수 3.3% 감소",
                "이용권(바우처) 도입과 관광 협력으로 지역사회 돌봄 자원화",
            ],
            "en": [
                "Ten nationally certified care-farming facilities on Jeju",
                "Depression score -35.4% for people with physical disabilities; stress index -3.3% for dementia programme",
                "Voucher scheme and tourism partnerships to embed it in community care",
            ],
        },
    },
    {
        "id": "miryang-dementia-integrated-care-2026-12-07",
        "date": "2026-12-07",
        "cat": "mental",
        "source": "아시아경제",
        "url": "https://www.asiae.co.kr/news/view.htm?idxno=2026120711394693634",
        "title": {
            "ko": "밀양시, 치매 예방부터 돌봄까지 통합 관리체계 강화",
            "en": "Miryang links dementia prevention, treatment and care in one system",
        },
        "summary": {
            "ko": "65세 이상 인구가 35%를 넘는 경남 밀양시가 치매안심센터를 중심으로 예방·검진·치료·돌봄·가족 지원을 묶은 통합 관리체계를 운영한다. 2026년에는 선별검사 6,395명, 진단검사 702명, 감별검사 136명을 했고, 검사비를 1인당 최대 23만 원까지 지원해 536명이 혜택을 받았다. 디지털 인지재활 장비를 경로당·보건진료소·주간보호센터로 넓히고, AI·IoT 안전 모니터링(90명)과 스마트 태그(117명)도 운영한다.",
            "en": "Miryang, where more than 35% of residents are 65 or older, runs an integrated dementia system centred on its dementia care centre, covering prevention, screening, treatment, care and family support. In 2026 it screened 6,395 people, carried out 702 diagnostic and 136 differential assessments, and reimbursed up to KRW 230,000 of testing costs for 536 people. Digital cognitive-rehabilitation equipment is being extended to senior centres, community clinics and day-care facilities, alongside AI·IoT safety monitoring (90 people) and smart tags (117).",
        },
        "points": {
            "ko": [
                "2026년 선별검사 6,395명·진단 702명·감별 136명, 검사비 최대 23만 원 지원(536명)",
                "디지털 인지재활 장비를 치매안심센터 밖 경로당·보건진료소·주간보호센터로 확대",
                "AI·IoT 안전 모니터링 90명, 스마트 태그 117명, 2027년 읍면 기억건강교실 확대",
            ],
            "en": [
                "2026: 6,395 screened, 702 diagnostic and 136 differential assessments; up to KRW 230,000 reimbursed for 536 people",
                "Cognitive-rehabilitation devices extended beyond the centre to senior centres, clinics and day care",
                "AI·IoT safety monitoring for 90 people, smart tags for 117; memory clinics to expand across towns in 2027",
            ],
        },
    },
    {
        "id": "donga-sts-medical-ai-2026-12-07",
        "date": "2026-12-07",
        "cat": "digital",
        "source": "파이낸셜뉴스",
        "url": "https://www.fnnews.com/news/202612071607055801",
        "title": {
            "ko": "동아에스티, 의료 AI 솔루션 3종 국내 독점 판매…디지털 헬스케어 확대",
            "en": "Dong-A ST to distribute three medical AI solutions exclusively in Korea",
        },
        "summary": {
            "ko": "동아에스티가 AI 기업 도우와 독점판매계약을 맺고 의료 AI 솔루션 3종을 공급한다. 의무기록 보조 '새록', AI 사전문진 '미리봄', 복약관리 '약먹자'로 진료·입원·복약을 아우른다. 기존 의약품·디지털 헬스케어 영업망을 활용해 보급을 넓히며, '새록'은 세브란스병원과 분당차병원에서 실증 중이다.",
            "en": "Dong-A ST signed an exclusive distribution deal with AI company Dou and will supply three medical AI solutions: 'Saerok' for documentation support, 'Miribom' for AI pre-consultation and 'Yakmeokja' for medication management, covering consultations, admissions and adherence. Distribution will use its existing pharmaceutical and digital-health sales network; Saerok is being piloted at Severance Hospital and Bundang CHA Hospital.",
        },
        "points": {
            "ko": [
                "도우와 독점판매계약, 의료 AI 3종 공급",
                "새록(의무기록 보조)·미리봄(AI 사전문진)·약먹자(복약관리)로 진료·입원·복약 전반을 담당",
                "기존 의약품·디지털 헬스케어 영업망으로 확대, 새록은 세브란스·분당차병원에서 실증",
            ],
            "en": [
                "Exclusive distribution deal with Dou for three medical AI products",
                "Documentation, AI pre-consultation and medication management cover the care pathway",
                "Rolled out through the existing sales network; Saerok piloted at Severance and Bundang CHA",
            ],
        },
    },
    {
        "id": "km-regional-care-review-2026-12-07",
        "date": "2026-12-07",
        "cat": "policy",
        "source": "뉴스1",
        "url": "https://www.news1.kr/bio/welfare-medical/6377966",
        "title": {
            "ko": "마을 순회진료부터 재택의료까지…한의약 지역돌봄 성과 공유",
            "en": "From village visits to home care: Korean medicine community care reviewed",
        },
        "summary": {
            "ko": "보건복지부와 한국한의약진흥원이 12월 4일 서울 삼정호텔에서 '2026년 한의약 육성 지역계획 수립 성과보고회 및 2027년 설명회'를 열었다. 전국 지자체 담당자 200여 명이 참석해 마을 순회진료와 장기요양 재택의료 등 지역 맞춤형 한의약 건강돌봄 사업의 성과를 나눴다. 2027년에도 지역계획 수립 지원을 이어가고, 기초자치단체 참여를 넓히기 위해 진흥원장상을 새로 만들었다.",
            "en": "The Ministry of Health and Welfare and the National Institute for Korean Medicine Development held a review of the 2026 local Korean medicine plans and a briefing on 2027 in Seoul on 4 December. About 200 local-government officials shared results from community programmes such as village visiting clinics and long-term-care home visits. Support for local planning continues in 2027, and a new institute director's award was created to widen participation by basic municipalities.",
        },
        "points": {
            "ko": [
                "복지부·한의약진흥원, 12월 4일 '2026년 한의약 육성 지역계획 성과보고회 및 2027년 설명회' 개최",
                "마을 순회진료·장기요양 재택의료 등 지역 맞춤형 한의약 건강돌봄 성과 공유",
                "2027년 지역계획 지원 지속, 기초자치단체 참여 확대를 위한 진흥원장상 신설",
            ],
            "en": [
                "Ministry and NIKOM held the 2026 local-plan review and 2027 briefing on 4 December",
                "Results shared for village visiting clinics, long-term-care home visits and other local models",
                "Local planning support continues in 2027; a new director's award encourages basic municipalities",
            ],
        },
    },
    {
        "id": "mohw-budget-2027-2026-12-03",
        "date": "2026-12-03",
        "cat": "policy",
        "source": "전자신문",
        "url": "https://www.etnews.com/20261203000507",
        "title": {
            "ko": "복지부 2027년 예산 153조 3,397억원…의료 AI·돌봄로봇 투자 확대",
            "en": "Health ministry's 2027 budget at KRW 153.3tn, with more for medical AI and care robots",
        },
        "summary": {
            "ko": "보건복지부의 2027년 총지출 예산이 153조 3,397억 원으로 확정됐다(올해 대비 11.5% 증가). 의료 AI 연구개발·실증, 바이오헬스산업 육성, 돌봄 로봇 보급 예산이 늘어난다. 노인일자리는 130만 개로 확대하고 비대면진료 시스템 구축 등 보건 분야 투자도 강화한다.",
            "en": "The Ministry of Health and Welfare's 2027 budget is set at KRW 153.34 trillion, 11.5% more than this year. Spending grows for medical AI research, development and demonstration, for the bio-health industry and for care-robot distribution. Senior jobs expand to 1.3 million and investment continues in areas such as telehealth systems.",
        },
        "points": {
            "ko": [
                "2027년 총지출 153조 3,397억 원, 올해 대비 11.5% 증가",
                "의료 AI 연구개발·실증, 바이오헬스 육성, 돌봄 로봇 보급 예산 확대",
                "노인일자리 130만 개로 확대, 비대면진료 시스템 구축 등 보건 투자 강화",
            ],
            "en": [
                "KRW 153.34tn total, up 11.5% year on year",
                "More for medical AI R&D and demonstration, bio-health and care robots",
                "Senior jobs to 1.3 million; continued investment in telehealth",
            ],
        },
    },
    {
        "id": "agetech-patents-2026-12-03",
        "date": "2026-12-03",
        "cat": "digital",
        "source": "경향신문",
        "url": "https://www.khan.co.kr/article/202612031131001",
        "title": {
            "ko": "고령자 돌봄 '에이지테크' 특허, 한국이 세계 최다",
            "en": "Korea leads the world in age-tech patents for older-adult care",
        },
        "summary": {
            "ko": "특허청 분석에 따르면 차세대 에이지테크(고령자 돌봄) 특허 출원에서 한국이 583건(45.8%)으로 세계 1위다. AI·IoT·센서·로봇을 활용해 건강·안전·자립을 지원하는 기술이 중심이며 한·중·일이 시장을 주도한다. 글로벌 노인 돌봄 보조로봇 시장은 2033년 약 98억 달러로 성장할 전망이다.",
            "en": "Korea holds the largest share of age-tech patent filings for older-adult care, with 583 applications (45.8%), according to a Korean Intellectual Property Office analysis. The patents centre on AI, IoT, sensors and robots that support health, safety and independence, with Korea, China and Japan leading. The global market for care-assist robots for older adults is projected to reach about USD 9.8 billion by 2033.",
        },
        "points": {
            "ko": [
                "특허청 분석, 고령자 돌봄 특허 한국 583건(45.8%)으로 세계 1위",
                "AI·IoT·센서·로봇 기반 건강·안전·자립 지원 기술이 중심, 한·중·일 주도",
                "글로벌 노인 돌봄 보조로봇 시장 2033년 약 98억 달러 전망",
            ],
            "en": [
                "583 filings (45.8%) put Korea first in care-related age-tech patents",
                "AI, IoT, sensors and robots for health, safety and independence; Korea, China, Japan lead",
                "Global care-assist robot market projected at about USD 9.8bn by 2033",
            ],
        },
    },
    {
        "id": "idac-motion-rehab-2026-12-03",
        "date": "2026-12-03",
        "cat": "digital",
        "source": "전자신문",
        "url": "https://www.etnews.com/20261203000470",
        "title": {
            "ko": "아이닥, 카메라 AI 동작인식 요추 재활 솔루션 공개",
            "en": "IDAC shows camera-based AI motion-recognition lumbar rehab solution",
        },
        "summary": {
            "ko": "아이닥이 소프트웨이브 2026에서 카메라 기반 AI 동작인식으로 요추 재활운동을 안내하는 솔루션을 선보였다. 신체 움직임을 게임 화면에 실시간으로 반영해 재활의 접근성과 지속성을 높이는 방식이다. 고령층과 웰니스 시장으로 확대하며 KIMES 2027 참가도 추진한다.",
            "en": "IDAC presented a lumbar rehabilitation solution at SOFTWAVE 2026 that uses camera-based AI motion recognition to guide exercise. Body movement is mirrored in a game screen in real time, aiming to make rehab more accessible and easier to sustain. The company is moving into the senior and wellness markets and plans to exhibit at KIMES 2027.",
        },
        "points": {
            "ko": [
                "소프트웨이브 2026에서 카메라 기반 AI 동작인식 요추 재활 솔루션 공개",
                "신체 움직임을 게임 화면에 실시간 반영해 재활 접근성·지속성 향상",
                "고령층·웰니스 시장 확대, KIMES 2027 참가 추진",
            ],
            "en": [
                "Camera-based AI motion recognition for lumbar rehab, shown at SOFTWAVE 2026",
                "Movement mirrored in a game in real time to improve access and adherence",
                "Expanding into senior and wellness markets; KIMES 2027 planned",
            ],
        },
    },
    {
        "id": "senior-centers-cognitive-gap-2026-12-02",
        "date": "2026-12-02",
        "cat": "mental",
        "source": "세계일보",
        "url": "https://www.segye.com/newsView/20261202503133",
        "title": {
            "ko": "경로당 많은 동네일수록 고립 노인의 기억력 저하 격차 작았다",
            "en": "Where senior centres are plentiful, the cognitive gap for isolated older adults shrinks",
        },
        "summary": {
            "ko": "국립중앙의료원 공동 연구팀이 65~84세 노인 13만 547명을 분석한 결과, 노인여가복지시설이 많은 지역일수록 사회적 고립에 따른 주관적 인지저하 격차가 작았다. 고립 노인의 인지저하 경험률은 35.7%로 비고립층(28.8%)보다 6.9%p 높았지만, 시설이 많은 지역에서는 격차가 1.2%p까지 줄었다. 농촌 지역에서 이런 효과가 더 뚜렷했다.",
            "en": "A National Medical Center research team analysed 130,547 people aged 65-84 and found that the gap in subjective cognitive decline between socially isolated and non-isolated older adults was smaller where more senior leisure and welfare facilities exist. Isolated adults reported cognitive decline at 35.7% versus 28.8% for others, a 6.9-point gap that narrowed to 1.2 points in facility-rich areas; the effect was clearer in rural regions.",
        },
        "points": {
            "ko": [
                "국립중앙의료원 공동 연구팀, 65~84세 노인 13만 547명 분석",
                "고립 노인 주관적 인지저하 35.7% vs 비고립 28.8%, 시설 많은 지역은 격차 1.2%p",
                "노인여가복지시설의 완충 효과는 농촌에서 더 뚜렷",
            ],
            "en": [
                "130,547 people aged 65-84 analysed by a National Medical Center team",
                "Subjective cognitive decline 35.7% vs 28.8%; gap down to 1.2 points where facilities are numerous",
                "The buffering effect of senior facilities was stronger in rural areas",
            ],
        },
    },
    {
        "id": "girincho-sleep-2026-11-27",
        "date": "2026-11-27",
        "cat": "mental",
        "source": "서울경제",
        "url": "https://www.sedaily.com/article/20120075",
        "title": {
            "ko": "기린초 추출물, 수면 유도 15% 단축·수면 시간 70% 증가",
            "en": "Rhodiola kirilowii extract cuts sleep latency 15% and lengthens sleep 70% in mice",
        },
        "summary": {
            "ko": "농촌진흥청과 아주대 연구진이 기린초 추출물의 수면 유도 효과를 생쥐 실험에서 확인했다. 기린초 투여군은 수면 유도 시간이 15%(2.7분) 줄고 수면 시간이 70%(127분) 늘었다. 건강보험심사평가원 통계로 2025년 불면증 진료 환자는 약 79.7만 명으로 2021년보다 19.2% 늘었다.",
            "en": "Researchers from the Rural Development Administration and Ajou University confirmed a sleep-inducing effect of Rhodiola kirilowii extract in mice. Treated animals fell asleep 15% faster (2.7 minutes) and slept 70% longer (127 minutes). Insomnia patients treated in 2025 numbered about 797,000, up 19.2% from 2021, according to Health Insurance Review and Assessment Service data.",
        },
        "points": {
            "ko": [
                "농촌진흥청·아주대, 기린초 추출물의 수면 유도 효과를 생쥐 실험에서 확인",
                "수면 유도 시간 15%(2.7분) 단축, 수면 시간 70%(127분) 증가",
                "2025년 불면증 진료 환자 약 79.7만 명, 2021년 대비 19.2% 증가",
            ],
            "en": [
                "Rural Development Administration and Ajou University tested the extract in mice",
                "Sleep latency -15% (2.7 min), sleep duration +70% (127 min)",
                "About 797,000 insomnia patients in 2025, up 19.2% from 2021",
            ],
        },
    },
    {
        "id": "comisa-insomnia-apnea-2026-11-26",
        "date": "2026-11-26",
        "cat": "mental",
        "source": "스포츠조선",
        "url": "https://www.sportschosun.com/life/2026-11-26/202611260100165520015256",
        "title": {
            "ko": "불면증 환자 30~35%, 수면무호흡증 동반…통합 치료 권고",
            "en": "30-35% of insomnia patients also have sleep apnoea, prompting calls for combined care",
        },
        "summary": {
            "ko": "하나이비인후과병원 분석에서 불면증 환자의 30~35%가 수면무호흡증을 함께 겪는 것으로 나타났다. 두 질환이 서로 증상을 악화시키는 악순환을 만들어 한쪽만 치료하면 위험이 커질 수 있다. 불면증 인지행동치료(CBT-I)와 양압기 병행 같은 통합 치료가 권장된다.",
            "en": "An analysis by Hana ENT Hospital found that 30-35% of insomnia patients also have sleep apnoea (COMISA). The two conditions can worsen each other, so treating only one may raise risk. Combined care, such as cognitive behavioural therapy for insomnia (CBT-I) alongside positive airway pressure, is recommended.",
        },
        "points": {
            "ko": [
                "하나이비인후과병원 분석, 불면증 환자 30~35%가 수면무호흡증 동반(COMISA)",
                "두 질환이 서로를 악화시키는 악순환, 한쪽만 치료하면 위험 커질 수 있어",
                "CBT-I와 양압기 병행 등 통합 치료 권고",
            ],
            "en": [
                "30-35% of insomnia patients also have sleep apnoea (COMISA)",
                "Each condition can worsen the other; treating one alone may raise risk",
                "CBT-I plus positive airway pressure recommended as combined care",
            ],
        },
    },
    {
        "id": "mfds-ai-device-2026-11-16",
        "date": "2026-11-16",
        "cat": "digital",
        "source": "전자신문",
        "url": "https://www.etnews.com/20261116000274",
        "title": {
            "ko": "식약처, AI 의료기기 허가 넘어 시장 진입까지 규제·수가 연계 논의",
            "en": "MFDS discusses linking approval and reimbursement for AI medical devices",
        },
        "summary": {
            "ko": "식약처가 '혁신의료기기 정책 포럼 2026'을 열고 AI 의료기기의 허가부터 건강보험 적용, 사이버보안까지 시장 진입 전 과정을 잇는 방안을 논의했다. 통합심사와 특례, 심사 사례를 공유하며 신속한 제품화와 국민 치료 기회 확대를 목표로 한다.",
            "en": "The Ministry of Food and Drug Safety held its 2026 Innovative Medical Device Policy Forum to discuss connecting the whole path to market for AI devices, from approval to health-insurance coverage and cybersecurity. Integrated review, special cases and review experience were shared, with the aim of faster commercialisation and wider access to treatment.",
        },
        "points": {
            "ko": [
                "'혁신의료기기 정책 포럼 2026'에서 AI 의료기기 시장 진입 전 과정 논의",
                "허가→건강보험 적용→사이버보안까지 통합심사·특례·심사 사례 공유",
                "신속한 제품화와 국민 치료 기회 확대가 목표",
            ],
            "en": [
                "Forum covered the full route to market for AI devices",
                "Approval, reimbursement and cybersecurity discussed with integrated review and special cases",
                "Aims at faster commercialisation and wider patient access",
            ],
        },
    },
    {
        "id": "korea-china-traditional-medicine-ai-2026-11-05",
        "date": "2026-11-05",
        "cat": "policy",
        "source": "이투데이",
        "url": "https://www.etoday.co.kr/news/view/2644487",
        "title": {
            "ko": "한·중 전통의학 공동연구 확대…AI·데이터 협력도 강화",
            "en": "Korea and China widen traditional-medicine research, adding AI and data cooperation",
        },
        "summary": {
            "ko": "보건복지부와 중국 국가중의약관리국이 제19차 전통의학협력조정위원회에서 합의의사록을 서명했다. 전통의학 학술·연구 협력과 인력 교류에 더해 AI·데이터 기반 의료기술 협력체계를 새로 추진한다. 2027년 중국에서 제20차 회의를 열어 이행 상황을 점검한다.",
            "en": "The Ministry of Health and Welfare and China's National Administration of Traditional Chinese Medicine signed agreed minutes at the 19th Traditional Medicine Cooperation Committee. Beyond academic and research cooperation and staff exchanges, the two sides will build a new cooperation framework for AI- and data-based medical technology. The 20th meeting, in China in 2027, will review progress.",
        },
        "points": {
            "ko": [
                "복지부·중국 국가중의약관리국, 제19차 전통의학협력조정위원회에서 합의의사록 서명",
                "학술·연구·인력 교류에 더해 AI·데이터 기반 의료기술 협력체계 신규 추진",
                "2027년 중국에서 제20차 회의, 이행 상황 점검",
            ],
            "en": [
                "Ministries signed agreed minutes at the 19th cooperation committee",
                "AI- and data-based medical technology added to academic, research and staff exchanges",
                "20th meeting in China in 2027 to review implementation",
            ],
        },
    },
    {
        "id": "km-innovation-briefing-2027-2026-12-14",
        "date": "2026-12-14",
        "cat": "policy",
        "source": "한국한의약진흥원 · IRIS",
        "url": "https://iris.go.kr/contents/retrieveBsnsDscrListView.do",
        "title": {
            "ko": "2027년도 한의약혁신기술개발사업 신규과제 공고 예비 설명회 안내",
            "en": "Pre-announcement briefing for 2027 Korean medicine innovation R&D projects",
        },
        "summary": {
            "ko": "한국한의약진흥원이 2026년 12월 14일 국가한의임상정보포털에 '2027년도 한의약혁신기술개발사업 신규과제 공고 예비 설명회' 안내를 올렸다. IRIS 사업설명회 게시판에도 같은 설명회가 'ONLINE개최'로 2026년 12월 16일 등록됐다. 2027년 신규과제 공고를 앞두고 사업 방향과 과제를 미리 안내하는 자리다.",
            "en": "The National Institute for Korean Medicine Development posted a notice on 14 December 2026 for a pre-announcement briefing on 2027 Korean medicine innovation R&D projects. The same briefing was listed on IRIS's programme-briefing board as an online event on 16 December 2026. It previews the direction and projects ahead of the 2027 call.",
        },
        "points": {
            "ko": [
                "국가한의임상정보포털 공지 2026-12-14(한국한의약진흥원)",
                "IRIS 사업설명회 게시판에 2026-12-16 등록, 방식은 ONLINE개최",
                "2027년 신규과제 공고 예비 설명회 — 세부 일시와 자료는 공지 첨부·IRIS에서 확인",
            ],
            "en": [
                "NIKOM notice on the national clinical portal, 14 December 2026",
                "Listed on IRIS's briefing board on 16 December 2026 as an online event",
                "Pre-call briefing for 2027 projects; check the notice attachment and IRIS for times and materials",
            ],
        },
    },
    {
        "id": "km-innovation-2026-round1-2026-01-13",
        "date": "2026-01-13",
        "cat": "policy",
        "source": "보건복지부",
        "url": "https://www.mohw.go.kr/board.es?mid=a10501010100&bid=0003&act=view&list_no=1488587",
        "title": {
            "ko": "2026년도 제1차 한의약혁신기술개발사업 신규지원 대상과제 공고",
            "en": "2026 first call for new Korean medicine innovation R&D projects",
        },
        "summary": {
            "ko": "보건복지부가 2026년 1월 13일 2026년도 제1차 한의약혁신기술개발사업 신규지원 대상과제를 공고했다. 가이드라인 개발, 한의의료기술 최적화 임상연구, 한의중개개인연구(신진도약형·창의비상형)가 대상이며 IRIS로 접수해 2월 11일 16시에 마감됐다. 공고 규모는 182.75억 원이고, 1월 16일 온라인 공고 설명회가 열렸다.",
            "en": "The Ministry of Health and Welfare announced the first 2026 call for new Korean medicine innovation R&D projects on 13 January 2026. Tracks covered guideline development, clinical research optimising Korean medicine techniques, and individual translational research (early-career and creative). Applications ran through IRIS and closed at 16:00 on 11 February. The call totalled KRW 18.275 billion, with an online briefing on 16 January.",
        },
        "points": {
            "ko": [
                "공고일 2026-01-13, IRIS 접수 마감 2026-02-11 16:00",
                "RFP: 가이드라인 개발·한의의료기술 최적화 임상연구·한의중개개인연구",
                "공고 규모 182.75억 원, 2026-01-16 온라인 공고 설명회",
            ],
            "en": [
                "Announced 13 January 2026; IRIS applications closed 16:00 on 11 February",
                "Tracks: guideline development, clinical research, individual translational research",
                "KRW 18.275bn; online briefing on 16 January 2026",
            ],
        },
    },
]


def main() -> None:
    items = sorted(ITEMS, key=lambda x: (x["date"], x["id"]), reverse=True)
    payload = {
        "updated": "2026-12-17",
        "generator": "bin/modu (KT 이음큐브 ieum / SKT 에이닷올 adot)",
        "count": len(items),
        "categories": [
            {"key": "mental", "ko": "한의정신·수면/치매", "en": "Korean medicine mental health · sleep · dementia"},
            {"key": "digital", "ko": "디지털헬스·돌봄로봇", "en": "Digital health · care robots"},
            {"key": "policy", "ko": "정책·과제 공고", "en": "Policy · funding notices"},
        ],
        "items": items,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {len(items)} items -> {OUT}")


if __name__ == "__main__":
    main()
