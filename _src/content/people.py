"""Professor Kwon page and Team Member page.

Professor content is written here; the Team Member page reads
`data/team.json` (edited at admin.beanalogue.com).
"""
from ._jsoncontent import team as _team_data

PROFESSOR = {
    "en": {
        "title": "Prof. Dr. Chan-Young Kwon — S&R Lab",
        "description": "Chan-Young Kwon, Associate Professor of Korean Medicine at Dong-eui "
        "University: neuropsychiatry, evidence-based integrative medicine, digital therapeutics.",
        "name": "Prof. Dr. Chan-Young Kwon",
        "eyebrow": "Principal Investigator",
        "role": "Associate Professor, Dong-Eui University of Korean Medicine",
        "photo": 2,
        "sections": [
            ("Current Positions", [
                "Associate Professor, Dong-Eui University of Korean Medicine",
                "Department Chair, Oriental Neuropsychiatry, Dong-Eui Medical Center",
            ]),
            ("Credentials", [
                "Licensed Korean Medical Doctor",
                "Korean Medicine Neuropsychiatrist",
            ]),
            ("Education", [
                "Ph.D. in Clinical Korean Medicine, Kyung-Hee University",
            ]),
            ("Editorial Roles", [
                "Associate Editor: Frontiers in Medicine (SCIE-indexed)",
                "Academic Editor: Innovations in Acupuncture and Medicine (ESCI-indexed)",
                "Editorial Board Member: Integrative Medicine Research (SCIE-indexed)",
            ]),
        ],
        "director_heading": "Research projects as Principal Investigator",
        "research_interests_heading": "Research Interests",
        "interests": [
            "Evidence-based medicine for integrative medicine (systematic review, meta-analysis, "
            "network meta-analysis)",
            "Clinical researches on mental health in the elderly, frailty, non-pharmacological "
            "treatments, mind-body medicine",
            "Digitalization of non-pharmacological and Korean medicine treatments",
            "Rights of healthcare consumers, shared decision-making",
        ],
        "lab_heading": "Laboratory",
        "lab": "Stress & Resilience Lab, Dong-eui University",
        "contact_heading": "Contact Information",
    },
    "ko": {
        "title": "권찬영 교수 — S&R Lab",
        "description": "동의대학교 한의과대학 권찬영 부교수. 신경정신의학, 근거 기반 통합의학, "
        "디지털 치료제 연구.",
        "name": "권찬영",
        "eyebrow": "연구책임자",
        "role": "동의대학교 한의과대학 부교수",
        "photo": 2,
        "sections": [
            ("현재 직위", [
                "동의대학교 한의과대학 부교수",
                "동의의료원 한방신경정신과 과장",
            ]),
            ("자격", [
                "한의사 면허",
                "한방신경정신과 전문의",
            ]),
            ("학력", [
                "경희대학교 한의학과 임상한의학 박사",
            ]),
            ("편집위원 활동", [
                "Associate Editor: Frontiers in Medicine (SCIE)",
                "Academic Editor: Innovations in Acupuncture and Medicine (ESCI)",
                "Editorial Board Member: Integrative Medicine Research (SCIE)",
            ]),
        ],
        "director_heading": "연구책임 과제",
        "research_interests_heading": "연구 관심 분야",
        "interests": [
            "통합의학의 근거 기반 의학 (체계적 문헌고찰, 메타분석, 네트워크 메타분석)",
            "노인 정신건강, 노쇠, 비약물적 치료, 심신의학의 임상연구",
            "비약물적 치료와 한의학 치료의 디지털화",
            "의료소비자 권리, 공유의사결정",
        ],
        "lab_heading": "연구실",
        "lab": "동의대학교 스트레스·회복탄력성 연구실 (S&R Lab)",
        "contact_heading": "연락처",
    },
}

TEAM = _team_data()

# Research-director projects shown on the professor page, aligned with /projects.
DIRECTOR_PROJECTS = {
    "en": {
        "in_progress": [
            ("microneedle-auricular-acupuncture",
             "Development of Next-generation Auricular Acupuncture Based on ABVN-targeting "
             "Microneedle Pharmacopuncture for Novel Sleep Disorder Treatment"),
            ("three-axis-breathing",
             "Construction of abdominal breathing dataset using 3-axis acceleration sensor and its "
             "clinical usability"),
            ("adaptive-digital-therapeutics",
             "Development of digital therapeutics for Hwa-byung based on digital sensing"),
            ("agetech-integrated-care",
             "AgeTech-Based Intelligent Integrated Care Support System"),
            ("kyung-ok-go-post-covid",
             "Kyung-ok-go for Post-COVID Fatigue: Clinical Efficacy Study"),
            ("anchor-ai-cognitive-screening",
             "AI Prediction Model for Early Screening of Cognitive Impairment in Older Adults "
             "Using Non-face-to-face Phone Calls (Year 2)"),
            ("sarcopenia-pharmacopuncture-pragmatic-rct",
             "Effectiveness of Korean Medicine for Healthy Ageing: A Pragmatic Randomized "
             "Controlled Trial of Pharmacopuncture for Sarcopenia"),
            ("on-device-ai-care-robot-cognitive-depression",
             "On-device AI Care Robot for Ageing in Place: A Cognitive and Depression Prevention "
             "Intervention Programme"),
            ("insomnia-pharmacopuncture-retrospective-emr",
             "Effectiveness and Safety of Pharmacopuncture for Insomnia: A Retrospective EMR "
             "Analysis"),
        ],
        "completed": [
            ("advancing-a-multinational-driver-emotion-monitoring-system",
             "Advancing a Multinational Driver Emotion Monitoring System Through Biosignal "
             "Integration and Computer Vision"),
            ("ict-based-mental-health-system",
             "ICT-Based Mental Health System for High-Risk Healthcare Workers"),
            ("suicide-prevention-evidence",
             "Evidence synthesis of Korean medicine treatments for suicidal behavior"),
            ("dementia-bpsd-evidence",
             "Evidence synthesis of Korean medicine treatments for non-cognitive symptoms of "
             "dementia"),
            ("korean-medicine-cpg-priority",
             "Priority Assessment for New Korean Medicine CPGs Development"),
            ("home-visit-care-cognitive-impairment",
             "Analysis of Health Improvement Evaluation in Korean Medicine Home-Visit Care for "
             "Patients with Cognitive Impairment"),
            ("emotion-garden",
             "Development of \u201cEmotion Garden\u201d: An AI-Emotion Analysis-Based Healing Content "
             "System Integrating Emotion Visualization and Sound"),
            ("care-call-emotional-cognitive-service",
             "Emotional and Cognitive Care-call Service for People at Risk of Depression and "
             "Cognitive Decline"),
            ("ipf-clinical-practice-guideline-cp",
             "Clinician Survey and Critical Pathway Development for a Korean Medicine Clinical "
             "Practice Guideline on Idiopathic Pulmonary Fibrosis"),
            ("km-secondary-data-quality-reporting-guideline",
             "Quality Appraisal Criteria and Systematic Reporting Guidance for Secondary Data "
             "Analysis in Korean Medicine"),
        ],
    },
    "ko": {
        "in_progress": [
            ("microneedle-auricular-acupuncture",
             "ABVN 표적 미세바늘 약침 기반 차세대 이침 개발: 새로운 수면장애 치료법"),
            ("three-axis-breathing",
             "3축 가속도 센서를 이용한 복식호흡 데이터셋 구축 및 임상 활용 가능성"),
            ("adaptive-digital-therapeutics",
             "디지털 센싱 기반 화병 디지털 치료제 개발"),
            ("agetech-integrated-care",
             "에이지테크 기반 지능형 통합돌봄 지원 시스템"),
            ("kyung-ok-go-post-covid",
             "경옥고의 코로나19 후유증 피로에 대한 임상적 유효성 연구"),
            ("anchor-ai-cognitive-screening",
             "비대면 통화 기반 고령자 인지장애 조기선별 AI 예측모델 개발 (2차년도)"),
            ("sarcopenia-pharmacopuncture-pragmatic-rct",
             "건강노화를 위한 한의치료 효용성: 근감소증 약침술 실용적 무작위 대조 임상시험"),
            ("on-device-ai-care-robot-cognitive-depression",
             "고령자 자립생활(AIP) 지원 온디바이스 AI 기반 돌봄로봇 인지·우울 예방 중재 "
             "프로그램 개발"),
            ("insomnia-pharmacopuncture-retrospective-emr",
             "불면 환자 대상 약침 시술의 유효성·안전성 후향적 EMR 분석 연구"),
        ],
        "completed": [
            ("advancing-a-multinational-driver-emotion-monitoring-system",
             "생체신호 통합과 컴퓨터 비전을 통한 다국적 운전자 감정 모니터링 시스템 고도화"),
            ("ict-based-mental-health-system", "고위험군 의료인을 위한 ICT 기반 정신건강 시스템"),
            ("suicide-prevention-evidence", "자살 관련 한의학 치료의 근거 종합"),
            ("dementia-bpsd-evidence", "치매 비인지증상에 대한 한의학 치료의 근거 종합"),
            ("korean-medicine-cpg-priority", "한의학 임상진료지침 개발 우선순위 평가"),
            ("home-visit-care-cognitive-impairment",
             "인지기능저하 환자의 한의 방문진료에 대한 건강개선 평가 분석"),
            ("emotion-garden",
             "\u2018감정 정원(Emotion Garden)\u2019: 감정 시각화와 소리를 통합한 AI 감정분석 기반 "
             "치유 콘텐츠 시스템 개발"),
            ("care-call-emotional-cognitive-service",
             "우울·인지저하 위험군 대상 정서·인지 케어콜 서비스 개발 및 사업화"),
            ("ipf-clinical-practice-guideline-cp",
             "만성심폐질환(IPF) 한의임상진료지침 설문 및 표준임상경로(CP) 개발 연구"),
            ("km-secondary-data-quality-reporting-guideline",
             "한의계 2차 자료원 분석 연구의 질 평가 기준 설정 및 체계적 보고 지침 개발"),
        ],
    },
}
