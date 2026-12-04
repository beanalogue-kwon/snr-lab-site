"""Projects page: 19 research projects — the 12 from the archive plus 7 added in
December 2026 (anchor AI screening, sarcopenia pragmatic RCT, on-device care
robot, care-call service, IPF guideline CP, secondary-data reporting guidance,
insomnia pharmacopuncture EMR), with corrections applied (Korean medicine typo,
ICT status aligned with the professor page, microneedle project title unified).
Only information suitable for the public site is included: no research budget
figures, grant numbers, staff names or accounting classifications."""

_COMMON_EN = {
    "overview_head": "Project Overview:",
    "innovation_head": "Innovation:",
}

EN = {
    "title": "Projects — S&R Lab",
    "description": "Nineteen research projects of S&R Lab, Dong-eui University: driver emotion "
    "monitoring, microneedle auricular acupuncture, Hwa-byung digital therapeutics, "
    "sarcopenia pharmacopuncture, AI screening and care technologies, and more.",
    "heading": "Projects",
    "eyebrow": "Research projects",
    "lede": "Nineteen funded research projects, nine in progress and ten completed — from digital "
    "therapeutics for Hwa-byung to AI screening and AgeTech care.",
    "inprogress_heading": "In progress",
    "completed_heading": "Completed",
    "items": [
        {
            "slug": "microneedle-auricular-acupuncture",
            "status": "in_progress",
            "title": "Development of Next-generation Auricular Acupuncture Based on ABVN-targeting "
            "Microneedle Pharmacopuncture for Novel Sleep Disorder Treatment",
            "short_title": "Microneedle Auricular Acupuncture for Sleep Disorders",
            "period": "2025–2030",
            "funder": "National Research Foundation of Korea",
            "image": 3,
            "overview": "This research develops a novel sleep disorder treatment by combining Korean "
            "ear acupuncture with modern microneedle technology.",
            "innovation": "We're bridging 2,000-year-old Korean acupuncture wisdom with 21st-century "
            "biomedical engineering to create a personalized, side-effect-free alternative to "
            "conventional sleep medications. This project represents S&R Lab's commitment to "
            "preserving traditional healing knowledge while advancing it through modern scientific "
            "innovation.",
        },
        {
            "slug": "adaptive-digital-therapeutics",
            "status": "in_progress",
            "title": "Adaptive Digital Therapeutics for Hwa-byung Using Biosensor Technology",
            "period": "2023–2027",
            "funder": "Korea Health Industry Development Institute",
            "image": 4,
            "overview": "This research develops the world's first digital therapeutic device "
            "specifically designed for Hwa-byung, a Korean culture-bound syndrome characterized by "
            "suppressed anger and stress-related symptoms.",
            "innovation": "We're creating a culturally-sensitive digital therapeutic that combines "
            "Korean medicine's holistic approach to Hwa-byung with precision biosensor technology and "
            "AI-driven personalization. This groundbreaking project demonstrates how indigenous "
            "healing wisdom can be enhanced and made globally accessible through thoughtful "
            "technological integration.",
        },
        {
            "slug": "three-axis-breathing",
            "status": "in_progress",
            "title": "3-Axis Sensor-Based Deep Breathing Analysis",
            "period": "2024–2026",
            "funder": "Korea Health Industry Development Institute",
            "image": 5,
            "overview": "This research builds comprehensive datasets of abdominal breathing patterns "
            "using 3-axis accelerometer technology to develop clinical applications for stress "
            "management and autonomic nervous system regulation.",
            "innovation": "We're transforming Korean breathing techniques into measurable, "
            "data-driven therapeutic interventions that can be monitored and optimized in real-time "
            "through wearable sensor technology. This project enables precise, objective assessment "
            "of breathing-based therapies, making traditional mind-body practices more accessible and "
            "clinically applicable in modern healthcare settings.",
        },
        {
            "slug": "kyung-ok-go-post-covid",
            "status": "in_progress",
            "title": "Kyung-ok-go for Post-COVID Fatigue: Clinical Efficacy Study",
            "period": "2024–2026",
            "funder": "Korea Institute of Oriental Medicine",
            "image": 6,
            "overview": "This clinical research investigates the effectiveness of Kyung-ok-go, a "
            "Korean herbal formula, in treating persistent fatigue symptoms following COVID-19 "
            "infection.",
            "innovation": "We're applying Korean medicine's holistic approach to modern "
            "pandemic-related health issues, demonstrating how ancient herbal wisdom can address "
            "contemporary medical challenges like post-COVID syndrome. This study bridges Korean "
            "medicine with modern infectious disease management, offering evidence-based alternatives "
            "for post-viral recovery and rehabilitation.",
        },
        {
            "slug": "agetech-integrated-care",
            "status": "in_progress",
            "title": "AgeTech-Based Intelligent Integrated Care Support System",
            "period": "2026–",
            "funder": "Ministry of Science and ICT",
            "image": 7,
            "overview": "This project develops an AI-driven AgeTech platform to streamline caregiving "
            "workflows and predict elderly health risks using a knowledge-based Clinical Decision "
            "Support System (CDSS). It aims to reduce administrative burdens in community care while "
            "providing precise, data-driven health monitoring.",
            "innovation": "We integrate multimodal AI for early health risk detection with "
            "field-optimized mobile interfaces. The system uniquely combines caregiver burnout "
            "prevention tools with personalized digital healing content for seniors, ensuring a "
            "reliable and sustainable care model. By lowering social healthcare costs and improving "
            "service quality, this system facilitates \u201cAging in Place (AIP)\u201d. It establishes "
            "a technology-driven ecosystem that enhances the well-being of both care recipients and "
            "frontline providers.",
        },
        {
            "slug": "anchor-ai-cognitive-screening",
            "status": "in_progress",
            "title": "AI Prediction Model for Early Screening of Cognitive Impairment in Older "
            "Adults Using Non-face-to-face Phone Calls (Year 2)",
            "period": "2026",
            "funder": "Busan Institute of Science and Technology Promotion (BISTEP) · Burning "
            "Sweet Potato Co., Ltd.",
            "image": 14,
            "overview": "The second year of an industry–academia collaboration that builds an AI "
            "model for early screening of cognitive impairment in older adults from ordinary "
            "non-face-to-face phone calls, so that people who rarely visit a clinic can still be "
            "screened from home.",
            "innovation": "Instead of requiring in-person testing, we read speech and conversation "
            "features from a routine call and turn it into a screening opportunity. Developed with "
            "an industry partner and validated with community-dwelling older adults, the model is "
            "meant to be a low-burden first step before formal cognitive assessment — and a "
            "practical tool for regional services that already reach seniors by telephone.",
        },
        {
            "slug": "sarcopenia-pharmacopuncture-pragmatic-rct",
            "status": "in_progress",
            "title": "Effectiveness of Korean Medicine for Healthy Ageing: A Pragmatic Randomized "
            "Controlled Trial of Pharmacopuncture for Sarcopenia",
            "period": "2026–2028",
            "funder": "Ministry of Science and ICT · Korea Institute of Oriental Medicine",
            "image": 15,
            "overview": "A pragmatic randomized controlled trial of pharmacopuncture for "
            "sarcopenia in older adults, designed to reflect how the treatment is actually "
            "delivered in Korean medicine practice rather than under tightly controlled "
            "experimental conditions.",
            "innovation": "Pragmatic trials answer the question clinicians and patients actually "
            "ask: does this work in usual care? By combining acupoint pharmacopuncture with "
            "standard care, with broad eligibility and routine outcome measures, the study aims "
            "at evidence that can be adopted directly for muscle strength, physical function and "
            "quality of life in age-related muscle loss.",
        },
        {
            "slug": "on-device-ai-care-robot-cognitive-depression",
            "status": "in_progress",
            "title": "On-device AI Care Robot for Ageing in Place: A Cognitive and Depression "
            "Prevention Intervention Programme",
            "period": "2026–2027",
            "funder": "Ministry of SMEs and Startups · Korea Technology and Information Promotion "
            "Agency for SMEs",
            "image": 16,
            "overview": "As a commissioned study within a care-robot development consortium, this "
            "project develops the cognitive-impairment and depression prevention programme that "
            "runs on an on-device AI care robot supporting ageing in place (AIP) for older adults "
            "living at home.",
            "innovation": "The intervention is designed for a robot rather than a clinic: short, "
            "repeatable sessions of cognitive stimulation and emotional care that fit daily life "
            "at home. On-device processing keeps voice and behaviour data on the device, "
            "addressing the privacy concerns that keep many older adults and their families from "
            "accepting camera- or cloud-based monitoring.",
        },
        {
            "slug": "insomnia-pharmacopuncture-retrospective-emr",
            "status": "in_progress",
            "title": "Effectiveness and Safety of Pharmacopuncture for Insomnia: A Retrospective "
            "EMR Analysis",
            "period": "2026",
            "funder": "Daejeon University Industry-Academic Cooperation Foundation",
            "image": 20,
            "overview": "A retrospective analysis of electronic medical records of patients "
            "treated for insomnia with pharmacopuncture in routine Korean medicine practice, "
            "examining sleep-related outcomes and adverse events.",
            "innovation": "Pharmacopuncture is widely used for insomnia but thinly documented in "
            "the literature. Analysing real treatment records rather than a controlled sample "
            "shows who actually receives the treatment, how it is combined with other care and "
            "what safety signals appear — the practical groundwork before a prospective trial.",
        },
        {
            "slug": "advancing-a-multinational-driver-emotion-monitoring-system",
            "status": "completed",
            "title": "Advancing a Multinational Driver Emotion Monitoring System Through Biosignal "
            "Integration and Computer Vision",
            "period": "2025–2026",
            "funder": "National Research Foundation of Korea",
            "image": 2,
            "overview": "This project develops an AI-driven multinational driver emotion monitoring "
            "system. It integrates biosignals and computer vision to accurately assess driver "
            "emotional states, enhancing road safety and well-being across diverse populations.",
            "innovation": "Our innovation is a culturally-adaptive driver emotion system. By "
            "combining diverse biosignals and computer vision, it offers a comprehensive, resilient "
            "understanding of driver emotions. This unique blend ensures cross-cultural "
            "applicability, setting a new standard for intelligent transportation with proactive, "
            "real-time emotional insights.",
        },
        {
            "slug": "suicide-prevention-evidence",
            "status": "completed",
            "title": "Evidence Synthesis of Korean Medicine Interventions for Suicide Prevention",
            "period": "2022–2025",
            "funder": "Korea Health Industry Development Institute",
            "image": 8,
            "overview": "This research investigates the potential role of Korean medicine "
            "practitioners in addressing Korea's high suicide rates by analyzing treatment patterns "
            "and developing evidence-based intervention protocols.",
            "innovation": "We're examining how Korea's extensive Korean medicine healthcare "
            "infrastructure can be leveraged as part of a comprehensive suicide prevention strategy, "
            "potentially expanding access to mental health support through trusted traditional "
            "medicine practitioners. This research addresses a critical public health challenge by "
            "exploring untapped resources within Korea's traditional healthcare system for early "
            "intervention and prevention strategies.",
        },
        {
            "slug": "dementia-bpsd-evidence",
            "status": "completed",
            "title": "Evidence Synthesis of Korean Medicine for Dementia BPSD Management",
            "period": "2020–2023",
            "funder": "Korea Health Industry Development Institute",
            "image": 9,
            "overview": "This systematic research synthesizes existing evidence on Korean medicine "
            "interventions for managing Behavioral and Psychological Symptoms of Dementia (BPSD), "
            "including agitation, depression, and sleep disturbances in dementia patients.",
            "innovation": "We're establishing evidence-based protocols for Korean medicine "
            "practitioners treating dementia-related behavioral symptoms, potentially offering safer "
            "alternatives to conventional psychotropic medications often used in BPSD management. "
            "This research provides crucial evidence for integrating Korean medicine into "
            "comprehensive dementia care, addressing the growing need for effective, low-risk "
            "interventions for elderly patients with complex behavioral symptoms.",
        },
        {
            "slug": "korean-medicine-cpg-priority",
            "status": "completed",
            "title": "Priority Assessment for New Korean Medicine CPGs Development",
            "period": "2021–2022",
            "funder": "National Institute for Korean Medicine Development",
            "image": 10,
            "overview": "This research identifies priority areas for developing new Korean medicine "
            "clinical practice guidelines by analyzing big data from the Health Insurance Review & "
            "Assessment Service and conducting systematic literature reviews.",
            "innovation": "We're using comprehensive healthcare data analytics combined with rigorous "
            "evidence synthesis methods to strategically guide the development of Korean medicine "
            "clinical practice guidelines, ensuring resources are allocated to areas of greatest "
            "clinical need and impact. This research provides essential groundwork for establishing "
            "evidence-based standards in Korean medicine practice, ultimately improving patient care "
            "quality and healthcare system efficiency.",
        },
        {
            "slug": "home-visit-care-cognitive-impairment",
            "status": "completed",
            "title": "Analysis of Health Improvement Evaluation in Korean Medicine Home-Visit Care for "
            "Patients with Cognitive Impairment",
            "period": "2025",
            "funder": "National Institute for Korean Medicine Development",
            "image": 11,
            "overview": "This project analyzes health improvement in cognitively impaired patients "
            "receiving Korean medicine home-visit care. We aim to quantify the benefits of these "
            "interventions to build evidence-based practice in Korean medicine.",
            "innovation": "Our innovation is the empirical evaluation of Korean medicine's impact in "
            "home-visit care for cognitive impairment, a largely under-researched area. This project "
            "establishes a quantitative framework to measure improvements, providing crucial "
            "evidence-based insights for policy and practice, thereby boosting the scientific "
            "credibility of Korean medicine home care.",
        },
        {
            "slug": "emotion-garden",
            "status": "completed",
            "title": "Development of \u201cEmotion Garden\u201d: An AI-Emotion Analysis-Based Healing "
            "Content System Integrating Emotion Visualization and Sound",
            "period": "2025",
            "funder": "Regional Innovation System Empowerment Programme",
            "image": 12,
            "overview": "This project develops \u201cEmotion Garden,\u201d an innovative healing system "
            "using AI emotion analysis to visualize user emotions and integrate them with responsive "
            "soundscapes. It aims to provide a personalized, dynamic environment for emotional "
            "regulation and healing.",
            "innovation": "Our key innovation is the holistic integration of AI emotion analysis with "
            "a real-time, multi-sensory healing experience. Unlike passive content, \u201cEmotion "
            "Garden\u201d offers an active, personalized therapeutic journey by transforming emotions "
            "into dynamic visual and auditory experiences. This interactive approach marks a "
            "significant advancement in digital well-being, offering a novel tool for emotional "
            "self-care.",
        },
        {
            "slug": "ict-based-mental-health-system",
            "status": "completed",
            "title": "ICT-Based Mental Health System for High-Risk Healthcare Workers",
            "period": "2021–2025",
            "funder": "Ministry of Science and ICT",
            "image": 13,
            "overview": "This research develops and evaluates a comprehensive smartphone application "
            "designed to manage occupational stress among healthcare workers, particularly nurses and "
            "other high-risk professional groups.",
            "innovation": "We're creating evidence-based digital mental health tools tailored to the "
            "unique stressors faced by healthcare professionals, integrating mindfulness practices "
            "with modern ICT solutions for sustainable stress management. This project addresses the "
            "critical mental health needs of frontline healthcare workers by providing convenient, "
            "professional-grade interventions through familiar smartphone technology.",
        },
        {
            "slug": "care-call-emotional-cognitive-service",
            "status": "completed",
            "title": "Emotional and Cognitive Care-call Service for People at Risk of Depression "
            "and Cognitive Decline",
            "period": "2026",
            "funder": "Busan Metropolitan City · Busan Economic Promotion Agency",
            "image": 17,
            "overview": "For a company that runs a care-call service for older adults living "
            "alone, this project developed and refined the conversational scenarios used in daily "
            "check-in calls, so that each call can also pick up signs of depression and cognitive "
            "decline.",
            "innovation": "Rather than adding another app, the project upgrades a channel older "
            "adults already use — the telephone. Structured, evidence-informed dialogue scenarios "
            "help call operators notice emotional and cognitive risk earlier and respond "
            "consistently, while keeping the conversation natural enough that recipients stay "
            "engaged.",
        },
        {
            "slug": "ipf-clinical-practice-guideline-cp",
            "status": "completed",
            "title": "Clinician Survey and Critical Pathway Development for a Korean Medicine "
            "Clinical Practice Guideline on Idiopathic Pulmonary Fibrosis",
            "period": "2026",
            "funder": "Wonkwang University Industry-Academic Cooperation Foundation",
            "image": 18,
            "overview": "Commissioned research supporting a Korean medicine clinical practice "
            "guideline for idiopathic pulmonary fibrosis (IPF): a survey of clinicians on current "
            "practice and needs, followed by a critical pathway (CP) that translates the "
            "guideline into the sequence of care a patient actually receives.",
            "innovation": "Guidelines often stop at recommendations; this project carries them "
            "into practice through a critical pathway. The survey makes the pathway reflect what "
            "Korean medicine doctors treating IPF actually do and need, so the result is usable in "
            "respiratory care rather than only citable.",
        },
        {
            "slug": "km-secondary-data-quality-reporting-guideline",
            "status": "completed",
            "title": "Quality Appraisal Criteria and Systematic Reporting Guidance for Secondary "
            "Data Analysis in Korean Medicine",
            "period": "2026",
            "funder": "Ministry of Health and Welfare · National Institute for Korean Medicine "
            "Development",
            "image": 19,
            "overview": "Secondary analyses of claims, registry and electronic medical record "
            "data are growing quickly in Korean medicine, yet there is no shared standard for "
            "appraising their quality or reporting them. This project reviews that literature and "
            "proposes quality appraisal criteria together with systematic reporting guidance.",
            "innovation": "We are building methodological infrastructure the field lacks: criteria "
            "that reviewers can apply to a secondary data study, and a reporting checklist authors "
            "can follow. The aim is comparability and reproducibility — so evidence generated from "
            "existing data can be trusted, compared and reused in policy and clinical decisions.",
        },
    ],
}

KO = {
    "title": "프로젝트 — S&R Lab",
    "description": "동의대학교 S&R Lab의 연구과제 19건. 운전자 감정 모니터링, 미세바늘 이침, 화병 "
    "디지털 치료제, 근감소증 약침, AI 선별·돌봄 기술 등.",
    "heading": "프로젝트",
    "eyebrow": "연구과제",
    "lede": "진행 중인 과제 9건과 완료된 과제 10건 — 화병 디지털 치료제부터 AI 선별과 "
    "에이지테크 돌봄까지.",
    "inprogress_heading": "진행 중",
    "completed_heading": "완료",
    "items": [
        {
            "slug": "microneedle-auricular-acupuncture",
            "status": "in_progress",
            "title": "ABVN 표적 미세바늘 약침 기반 차세대 이침 개발: 새로운 수면장애 치료법",
            "short_title": "수면장애를 위한 미세바늘 이침",
            "period": "2025–2030",
            "funder": "한국연구재단",
            "image": 3,
            "overview": "한의학의 이침(귀 침)과 현대 미세바늘 기술을 결합해 새로운 수면장애 치료법을 "
            "개발하는 연구입니다.",
            "innovation": "2천 년의 한의학 침술 지혜와 21세기 생의학 공학을 연결해, 기존 수면제를 "
            "대체할 개인 맞춤형·부작용 없는 치료법을 만듭니다. 이 과제는 전통 치유 지식을 보존하면서 "
            "현대 과학적 혁신으로 발전시키려는 S&R Lab의 의지를 보여줍니다.",
        },
        {
            "slug": "adaptive-digital-therapeutics",
            "status": "in_progress",
            "title": "생체센서 기술을 활용한 화병 적응형 디지털 치료제",
            "period": "2023–2027",
            "funder": "한국보건산업진흥원",
            "image": 4,
            "overview": "억눌린 분노와 스트레스 관련 증상을 특징으로 하는 한국의 문화권 증후군인 "
            "화병을 위해 세계 최초로 설계된 디지털 치료기기를 개발하는 연구입니다.",
            "innovation": "화병에 대한 한의학의 전인적 접근을 정밀 생체센서 기술 및 AI 기반 개인화와 "
            "결합한 문화 감수성 있는 디지털 치료제를 만듭니다. 이 과제는 토착 치유 지혜가 신중한 "
            "기술 통합을 통해 어떻게 확장되어 세계적으로 접근 가능해질 수 있는지를 보여줍니다.",
        },
        {
            "slug": "three-axis-breathing",
            "status": "in_progress",
            "title": "3축 센서 기반 복식호흡 분석",
            "period": "2024–2026",
            "funder": "한국보건산업진흥원",
            "image": 5,
            "overview": "3축 가속도계 기술로 복부 호흡 패턴의 포괄적 데이터셋을 구축해 스트레스 관리와 "
            "자율신경 조절을 위한 임상 응용을 개발하는 연구입니다.",
            "innovation": "한국적 호흡 수행을 측정 가능한 데이터 기반 치료적 개입으로 바꾸어, "
            "웨어러블 센서로 실시간 모니터링하고 최적화할 수 있게 합니다. 호흡 기반 치료를 정밀하고 "
            "객관적으로 평가할 수 있게 하여, 전통 심신 수행을 현대 의료에서 더 접근 가능하고 임상적으로 "
            "적용 가능하게 만듭니다.",
        },
        {
            "slug": "kyung-ok-go-post-covid",
            "status": "in_progress",
            "title": "경옥고의 코로나19 후유증 피로에 대한 임상적 유효성 연구",
            "period": "2024–2026",
            "funder": "한국한의학연구원",
            "image": 6,
            "overview": "코로나19 감염 후 지속되는 피로 증상 치료에 한약 처방인 경옥고가 얼마나 "
            "효과적인지 조사하는 임상연구입니다.",
            "innovation": "한의학의 전인적 접근을 팬데믹 관련 현대적 건강 문제에 적용해, 오래된 본초 "
            "지혜가 코로나 후유증 같은 현대 의학적 난제를 어떻게 다룰 수 있는지 보여줍니다. 한의학을 "
            "현대 감염병 관리와 연결해 바이러스 감염 후 회복과 재활에 근거 기반 대안을 제시합니다.",
        },
        {
            "slug": "agetech-integrated-care",
            "status": "in_progress",
            "title": "에이지테크 기반 지능형 통합돌봄 지원 시스템",
            "period": "2026–",
            "funder": "과학기술정보통신부",
            "image": 7,
            "overview": "지식 기반 임상의사결정지원시스템(CDSS)을 활용해 돌봄 업무 흐름을 간소화하고 "
            "노인의 건강 위험을 예측하는 AI 기반 에이지테크 플랫폼을 개발합니다. 지역사회 돌봄의 행정 "
            "부담을 줄이면서 정밀하고 데이터에 기반한 건강 모니터링을 제공하는 것이 목표입니다.",
            "innovation": "조기 건강 위험 탐지를 위한 다중모달 AI와 현장에 최적화된 모바일 "
            "인터페이스를 통합합니다. 돌봄 제공자의 소진 예방 도구와 노인을 위한 개인 맞춤형 디지털 "
            "치유 콘텐츠를 결합해 안정적이고 지속 가능한 돌봄 모델을 구현합니다. 사회적 의료비를 "
            "낮추고 서비스 질을 높여 \u2018지역사회 계속 거주(Aging in Place, AIP)\u2019를 가능하게 "
            "하며, 돌봄 받는 사람과 현장 제공자 모두의 안녕을 높이는 기술 생태계를 구축합니다.",
        },
        {
            "slug": "anchor-ai-cognitive-screening",
            "status": "in_progress",
            "title": "비대면 통화 기반 고령자 인지장애 조기선별 AI 예측모델 개발 (2차년도)",
            "period": "2026",
            "funder": "부산과학기술고등교육진흥원(BISTEP) · (주)불타는고구마",
            "image": 14,
            "overview": "산학연 공동연구의 2차년도 과제입니다. 고령자가 일상에서 하는 비대면 전화 "
            "통화만으로 인지장애를 조기에 선별하는 AI 예측모델을 개발해, 진료실을 자주 찾기 어려운 "
            "어르신도 집에서 선별의 출발점에 설 수 있게 하는 것이 목표입니다.",
            "innovation": "대면 검사를 전제로 하지 않고 통화 속 말과 대화의 특징을 분석해, "
            "일상적인 안부 전화를 선별의 기회로 바꿉니다. 기업 파트너와 함께 지역사회 어르신을 "
            "대상으로 검증해, 정식 인지평가에 앞선 부담 낮은 1차 선별 도구이자 전화로 어르신께 닿는 "
            "지역 돌봄 서비스의 실용 도구가 되도록 합니다.",
        },
        {
            "slug": "sarcopenia-pharmacopuncture-pragmatic-rct",
            "status": "in_progress",
            "title": "건강노화를 위한 한의치료 효용성: 근감소증 약침술 실용적 무작위 대조 임상시험",
            "period": "2026–2028",
            "funder": "과학기술정보통신부 · 한국한의학연구원",
            "image": 15,
            "overview": "노인의 근감소증에 대한 약침술의 효과를, 통제된 실험 조건이 아니라 한의 "
            "임상에서 실제로 시행되는 방식 그대로 설계한 실용적 무작위 대조 임상시험(Pragmatic "
            "RCT)으로 평가합니다.",
            "innovation": "임상의와 환자가 실제로 묻는 질문, 곧 ‘진료 현장에서도 효과가 있는가’에 "
            "답하는 설계입니다. 경혈 약침과 표준 치료를 결합하고 대상 범위와 평가 지표를 일상 진료에 "
            "맞춰, 노화에 따른 근육 감소에서 근력·신체 기능·삶의 질에 바로 적용할 수 있는 근거를 "
            "만들고자 합니다.",
        },
        {
            "slug": "on-device-ai-care-robot-cognitive-depression",
            "status": "in_progress",
            "title": "고령자 자립생활(AIP) 지원 온디바이스 AI 기반 돌봄로봇 인지·우울 예방 중재 "
            "프로그램 개발",
            "period": "2026–2027",
            "funder": "중소벤처기업부 · 중소기업기술정보진흥원",
            "image": 16,
            "overview": "돌봄로봇 개발 컨소시엄의 위탁연구로, 고령자의 자립생활(Aging in Place)을 "
            "돕는 온디바이스 AI 돌봄로봇에 탑재되는 인지장애·우울 예방 중재 프로그램을 "
            "개발합니다.",
            "innovation": "이 중재는 진료실이 아니라 로봇을 위해 설계됩니다. 집에서의 하루 일과에 "
            "맞춰 짧게 반복할 수 있는 인지 자극과 정서 돌봄 세션으로 구성되며, 온디바이스 처리를 "
            "통해 음성·행동 데이터를 기기 안에 두어 카메라·클라우드 기반 모니터링에 대한 어르신과 "
            "가족의 프라이버시 우려를 덜어 줍니다.",
        },
        {
            "slug": "insomnia-pharmacopuncture-retrospective-emr",
            "status": "in_progress",
            "title": "불면 환자 대상 약침 시술의 유효성·안전성 후향적 EMR 분석 연구",
            "period": "2026",
            "funder": "대전대학교산학협력단",
            "image": 20,
            "overview": "한의 임상에서 불면으로 약침 시술을 받은 환자의 전자의무기록을 후향적으로 "
            "분석해 수면 관련 성과와 이상반응을 확인하는 연구입니다.",
            "innovation": "불면에 약침이 널리 쓰이지만 문헌 기록은 적습니다. 통제된 표본이 아니라 "
            "실제 진료 기록을 분석해 어떤 환자가 치료를 받고 다른 치료와 어떻게 병행되는지, "
            "안전성 신호는 무엇인지를 포착해, 전향적 임상시험을 설계하기 전에 필요한 현장 근거를 "
            "마련합니다.",
        },
        {
            "slug": "advancing-a-multinational-driver-emotion-monitoring-system",
            "status": "completed",
            "title": "생체신호 통합과 컴퓨터 비전을 통한 다국적 운전자 감정 모니터링 시스템 고도화",
            "period": "2025–2026",
            "funder": "한국연구재단",
            "image": 2,
            "overview": "AI 기반 다국적 운전자 감정 모니터링 시스템을 개발하는 과제입니다. 생체신호와 "
            "컴퓨터 비전을 통합해 운전자의 감정 상태를 정확히 평가함으로써 다양한 인구집단에서 도로 "
            "안전과 안녕을 높입니다.",
            "innovation": "혁신은 문화 적응형 운전자 감정 시스템입니다. 다양한 생체신호와 컴퓨터 "
            "비전을 결합해 운전자 감정을 포괄적이고 견고하게 이해합니다. 이 결합은 문화 간 적용 "
            "가능성을 확보하고, 실시간 감정 통찰을 갖춘 지능형 교통의 새로운 기준을 세웁니다.",
        },
        {
            "slug": "suicide-prevention-evidence",
            "status": "completed",
            "title": "자살예방을 위한 한의학 중재의 근거 종합",
            "period": "2022–2025",
            "funder": "한국보건산업진흥원",
            "image": 8,
            "overview": "우리나라의 높은 자살률에 대응해 치료 양상을 분석하고 근거 기반 중재 "
            "프로토콜을 개발함으로써, 한의사가 맡을 수 있는 잠재적 역할을 조사하는 연구입니다.",
            "innovation": "국내의 폭넓은 한의 의료 인프라가 포괄적 자살예방 전략의 일부로 활용될 수 "
            "있는지 검토해, 신뢰받는 전통의료 종사자를 통해 정신건강 지원 접근성을 넓힐 가능성을 "
            "봅니다. 전통 의료 체계 안의 미활용 자원을 조기 개입과 예방 전략으로 탐색하며 중요한 "
            "공중보건 과제에 대응합니다.",
        },
        {
            "slug": "dementia-bpsd-evidence",
            "status": "completed",
            "title": "치매 환자의 행동심리증상(BPSD) 관리를 위한 한의학 근거 종합",
            "period": "2020–2023",
            "funder": "한국보건산업진흥원",
            "image": 9,
            "overview": "초조, 우울, 수면장애 등 치매 환자의 행동심리증상(BPSD) 관리에 대한 한의학 "
            "중재의 기존 근거를 종합하는 체계적 연구입니다.",
            "innovation": "치매 관련 행동 증상을 치료하는 한의사의 근거 기반 프로토콜을 정립해, BPSD "
            "관리에 흔히 쓰이는 기존 항정신병 약물의 안전한 대안을 제시할 수 있습니다. 복합적인 행동 "
            "증상을 가진 노인 환자에게 효과적이고 위험 부담이 낮은 개입이 필요한 상황에서, 한의학을 "
            "포괄적 치매 돌봄에 통합하는 근거를 제공합니다.",
        },
        {
            "slug": "korean-medicine-cpg-priority",
            "status": "completed",
            "title": "한의학 임상진료지침 개발 우선순위 평가",
            "period": "2021–2022",
            "funder": "한국한의약진흥원",
            "image": 10,
            "overview": "건강보험심사평가원의 빅데이터를 분석하고 체계적 문헌고찰을 수행해, 새로운 "
            "한의학 임상진료지침을 개발할 우선순위 영역을 도출하는 연구입니다.",
            "innovation": "포괄적 의료데이터 분석과 엄격한 근거 종합 방법을 결합해 임상적 필요와 "
            "영향이 가장 큰 영역에 자원이 배분되도록 한의학 임상진료지침 개발을 전략적으로 이끕니다. "
            "근거 기반 표준 정립의 토대를 마련해 환자 진료의 질과 의료체계 효율을 높입니다.",
        },
        {
            "slug": "home-visit-care-cognitive-impairment",
            "status": "completed",
            "title": "인지기능저하 환자의 한의 방문진료에 대한 건강개선 평가 분석",
            "period": "2025",
            "funder": "한국한의약진흥원",
            "image": 11,
            "overview": "한의 방문진료를 받는 인지기능저하 환자의 건강 개선을 분석하는 과제입니다. "
            "중재의 이점을 정량화해 한의학의 근거 기반 임상 확립을 목표로 합니다.",
            "innovation": "상대적으로 연구가 부족했던 인지기능저하 환자의 방문진료에서 한의학의 영향을 "
            "실증적으로 평가한다는 점이 혁신입니다. 개선도를 측정하는 정량적 틀을 마련해 정책과 "
            "임상에 근거 기반 통찰을 제공하고, 한의 재택 돌봄의 과학적 신뢰도를 높입니다.",
        },
        {
            "slug": "emotion-garden",
            "status": "completed",
            "title": "\u2018감정 정원(Emotion Garden)\u2019: 감정 시각화와 소리를 통합한 AI "
            "감정분석 기반 치유 콘텐츠 시스템 개발",
            "period": "2025",
            "funder": "지역혁신(RIS) 사업",
            "image": 12,
            "overview": "AI 감정분석으로 사용자의 감정을 시각화하고 반응형 사운드스케이프와 결합하는 "
            "혁신적 치유 시스템 \u2018Emotion Garden\u2019을 개발하는 과제입니다. 개인 맞춤형·역동적 "
            "환경에서 감정 조절과 치유를 돕는 것을 목표로 합니다.",
            "innovation": "핵심 혁신은 AI 감정분석과 실시간 다감각 치유 경험의 전인적 통합입니다. "
            "수동적 콘텐츠와 달리 감정을 역동적 시청각 경험으로 전환해 능동적이고 개인화된 치유 "
            "여정을 제공합니다. 이 상호작용적 접근은 디지털 웰빙의 진전으로, 감정 자기돌봄을 위한 "
            "새로운 도구를 제시합니다.",
        },
        {
            "slug": "ict-based-mental-health-system",
            "status": "completed",
            "title": "고위험군 의료인을 위한 ICT 기반 정신건강 시스템",
            "period": "2021–2025",
            "funder": "과학기술정보통신부",
            "image": 13,
            "overview": "간호사를 비롯한 고위험군 전문직 종사자의 직무 스트레스를 관리하는 포괄적 "
            "스마트폰 애플리케이션을 개발하고 평가하는 연구입니다.",
            "innovation": "의료 전문가가 겪는 특유의 스트레스 요인에 맞춘 근거 기반 디지털 정신건강 "
            "도구를 만들어, 마음챙김 수행과 현대 ICT를 결합한 지속 가능한 스트레스 관리를 제공합니다. "
            "익숙한 스마트폰 기술을 통해 편리하고 전문가 수준의 개입을 제공함으로써 일선 의료인의 "
            "중요한 정신건강 요구에 대응합니다.",
        },
        {
            "slug": "care-call-emotional-cognitive-service",
            "status": "completed",
            "title": "우울·인지저하 위험군 대상 정서·인지 케어콜 서비스 개발 및 사업화",
            "period": "2026",
            "funder": "부산광역시 · 재단법인 부산경제진흥원",
            "image": 17,
            "overview": "독거노인 대상 케어콜 서비스를 운영하는 기업과 함께, 일상적인 안부 전화에 "
            "쓰이는 대화 시나리오를 고도화해 통화 한 번으로 우울과 인지저하의 위험 신호까지 살필 "
            "수 있도록 한 연구입니다.",
            "innovation": "새로운 앱을 더하는 대신 어르신이 이미 쓰고 있는 전화라는 통로를 "
            "업그레이드합니다. 근거에 기반한 구조화된 대화 시나리오로 상담원이 정서·인지 위험을 더 "
            "이르게 알아차리고 일관되게 대응하도록 하면서도, 대화가 자연스러워 어르신이 계속 통화에 "
            "응하도록 만드는 데 중점을 두었습니다.",
        },
        {
            "slug": "ipf-clinical-practice-guideline-cp",
            "status": "completed",
            "title": "만성심폐질환(IPF) 한의임상진료지침 설문 및 표준임상경로(CP) 개발 연구",
            "period": "2026",
            "funder": "원광대학교산학협력단",
            "image": 18,
            "overview": "특발성 폐심유증(IPF) 한의임상진료지침을 뒷받침하는 용역연구로, 임상의의 "
            "현재 진료 실태와 요구를 설문으로 확인한 뒤, 지침을 환자가 실제로 받는 진료의 순서로 "
            "옮긴 표준임상경로(CP)를 개발했습니다.",
            "innovation": "지침이 권고에서 멈추지 않고 진료 현장까지 이어지도록 CP로 완성한 점이 "
            "핵심입니다. 설문을 통해 IPF를 진료하는 한의사의 실제 수행과 필요를 반영해, 인용되는 "
            "문서가 아니라 호흡기 진료에서 실제로 쓰이는 문서가 되도록 했습니다.",
        },
        {
            "slug": "km-secondary-data-quality-reporting-guideline",
            "status": "completed",
            "title": "한의계 2차 자료원 분석 연구의 질 평가 기준 설정 및 체계적 보고 지침 개발",
            "period": "2026",
            "funder": "보건복지부 · 한국한의약진흥원",
            "image": 19,
            "overview": "청구자료·등록자료·전자의무기록을 활용한 2차 자료원 분석 연구가 한의계에서 "
            "빠르게 늘고 있지만, 그 질을 평가하거나 결과를 보고하는 공통 기준은 없습니다. 이 과제는 "
            "그 문헌을 검토해 질 평가 기준과 체계적 보고 지침을 마련했습니다.",
            "innovation": "한의계에 없던 방법론적 기반을 만듭니다. 연구자에게는 따를 수 있는 보고 "
            "체크리스트를, 심사자에게는 적용할 수 있는 질 평가 기준을 제공해, 기존 데이터로 만든 "
            "근거를 서로 비교하고 재현하며 정책과 임상 결정에 다시 쓸 수 있게 하는 것이 목표입니다.",
        },
    ],
}
