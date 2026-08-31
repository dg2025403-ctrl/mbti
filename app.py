import streamlit as st

# ============================================================
# 🧭 MBTI CAREER LAB
# 청소년 진로 탐색 프로그램
# ============================================================

st.set_page_config(
    page_title="MBTI Career Lab",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# 🎨 디자인 CSS
# HTML 태그를 직접 출력하지 않고 CSS만 사용
# ============================================================

st.markdown("""
<style>

/* 전체 페이지 */
.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(120, 100, 255, 0.12), transparent 25%),
        radial-gradient(circle at 90% 20%, rgba(0, 180, 255, 0.10), transparent 25%),
        linear-gradient(180deg, #f7f8ff 0%, #ffffff 55%, #f6f8ff 100%);
}

/* 최대 너비 */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* 제목 */
h1 {
    color: #242943;
    font-weight: 900 !important;
    letter-spacing: -1.5px;
}

h2 {
    color: #292e4a;
    font-weight: 800 !important;
}

h3 {
    color: #303550;
    font-weight: 750 !important;
}

/* 일반 글 */
p {
    color: #687089;
}

/* 구분선 */
hr {
    margin: 2rem 0 !important;
    border: none !important;
    border-top: 1px solid rgba(120, 125, 160, 0.15) !important;
}

/* 선택 박스 */
div[data-baseweb="select"] > div {
    border-radius: 14px !important;
    border: 1px solid #dfe3f1 !important;
    background: white !important;
}

/* 라디오 버튼 */
div[data-testid="stRadio"] label {
    background: #ffffff;
    border: 1px solid #e4e7f1;
    padding: 13px 17px;
    border-radius: 13px;
    margin-bottom: 8px;
    transition: 0.2s;
}

div[data-testid="stRadio"] label:hover {
    border-color: #8b7cf6;
    background: #f7f5ff;
}

/* 기본 버튼 */
.stButton > button {
    width: 100%;
    border: none;
    border-radius: 15px;
    padding: 0.8rem 1rem;
    font-weight: 800;
    font-size: 17px;
    color: white;
    background: linear-gradient(135deg, #6c63ff, #8067f5);
    box-shadow: 0 8px 20px rgba(108, 99, 255, 0.22);
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 26px rgba(108, 99, 255, 0.3);
}

/* 정보 / 성공 / 경고 박스 */
div[data-testid="stAlert"] {
    border-radius: 16px !important;
}

/* Metric */
div[data-testid="metric-container"] {
    background: white;
    border: 1px solid #e5e8f2;
    border-radius: 18px;
    padding: 18px !important;
    box-shadow: 0 6px 18px rgba(40, 50, 90, 0.06);
}

/* 체크박스 */
div[data-testid="stCheckbox"] {
    background: white;
    border: 1px solid #e7e9f2;
    border-radius: 13px;
    padding: 10px 15px;
    margin: 6px 0;
}

/* 캡션 */
.stCaption {
    color: #8b91a5 !important;
}

/* 진행바 */
div[data-testid="stProgress"] > div > div {
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 🧠 MBTI 데이터
# ============================================================

mbti_data = {

    "ISTJ": {
        "description": "책임감이 강하고 꼼꼼하며 계획적으로 행동하는 경향이 있습니다.",
        "keywords": "📋 체계적 · 🎯 책임감 · 🔎 꼼꼼함",
        "jobs": [
            ("회계사", "숫자와 자료를 정확하게 관리하고 분석하는 직업입니다."),
            ("공무원", "규칙과 절차를 바탕으로 책임감 있게 업무를 수행합니다."),
            ("품질관리원", "제품이나 서비스의 품질을 확인하고 문제를 찾아냅니다.")
        ]
    },

    "ISFJ": {
        "description": "주변 사람을 배려하고 성실하며 안정적인 환경을 선호하는 경향이 있습니다.",
        "keywords": "💙 배려 · 🤝 협력 · 🌱 성실함",
        "jobs": [
            ("간호사", "사람을 세심하게 살피고 도움을 제공하는 직업입니다."),
            ("사회복지사", "사람들의 어려움을 이해하고 필요한 도움을 연결합니다."),
            ("교사", "학생들의 학습과 성장을 돕는 직업입니다.")
        ]
    },

    "INFJ": {
        "description": "사람을 깊이 이해하고 의미 있는 목표를 중요하게 생각하는 경향이 있습니다.",
        "keywords": "💭 통찰력 · ❤️ 공감 · 🌱 성장",
        "jobs": [
            ("상담사", "사람의 이야기를 듣고 문제 해결을 돕습니다."),
            ("작가", "자신의 생각과 가치관을 글로 표현합니다."),
            ("교육기획자", "사람의 성장과 학습을 위한 프로그램을 기획합니다.")
        ]
    },

    "INTJ": {
        "description": "논리적으로 생각하고 장기적인 계획과 문제 해결을 중요하게 생각합니다.",
        "keywords": "🧠 분석 · ♟ 전략 · 🎯 계획",
        "jobs": [
            ("데이터 분석가", "데이터를 분석해 문제의 원인과 패턴을 찾습니다."),
            ("소프트웨어 개발자", "논리적 사고를 이용해 프로그램을 개발합니다."),
            ("연구원", "관심 분야를 깊이 탐구하고 새로운 지식을 발견합니다.")
        ]
    },

    "ISTP": {
        "description": "실제적인 문제를 직접 해결하고 새로운 방법을 시도하는 것을 좋아합니다.",
        "keywords": "🔧 실용성 · ⚙️ 문제해결 · 🚀 실행력",
        "jobs": [
            ("기계공학 기술자", "기계의 원리를 이해하고 실제적인 문제를 해결합니다."),
            ("정비사", "장비나 기계의 문제를 직접 확인하고 해결합니다."),
            ("개발자", "논리적인 방법으로 다양한 문제를 해결합니다.")
        ]
    },

    "ISFP": {
        "description": "감각이 섬세하고 자유롭게 생각하며 자신의 가치관을 중요하게 생각합니다.",
        "keywords": "🎨 감각 · 🌿 자유로움 · 💜 가치관",
        "jobs": [
            ("디자이너", "시각적 요소를 활용하여 아이디어를 표현합니다."),
            ("사진작가", "자신만의 시각으로 세상을 표현합니다."),
            ("플로리스트", "꽃과 식물을 활용해 공간을 디자인합니다.")
        ]
    },

    "INFP": {
        "description": "상상력이 풍부하고 자신의 가치관과 감정을 중요하게 생각합니다.",
        "keywords": "✨ 창의성 · 💭 상상력 · ❤️ 공감",
        "jobs": [
            ("작가", "상상력과 자신의 생각을 글로 표현합니다."),
            ("콘텐츠 기획자", "새로운 아이디어를 콘텐츠로 발전시킵니다."),
            ("상담사", "다른 사람의 이야기를 공감하고 이해합니다.")
        ]
    },

    "INTP": {
        "description": "호기심이 많고 논리적으로 생각하며 새로운 아이디어를 탐구합니다.",
        "keywords": "🧠 호기심 · 🔬 분석 · 💡 아이디어",
        "jobs": [
            ("연구원", "새로운 현상을 탐구하고 원리를 분석합니다."),
            ("프로그래머", "복잡한 문제를 논리적으로 해결합니다."),
            ("데이터 과학자", "데이터에서 의미 있는 패턴을 찾아냅니다.")
        ]
    },

    "ESTP": {
        "description": "활동적이고 현실적인 문제에 빠르게 대응하는 편입니다.",
        "keywords": "⚡ 실행력 · 🏃 활동성 · 🎯 현실감각",
        "jobs": [
            ("영업 전문가", "사람들과 소통하고 상황에 맞게 빠르게 대응합니다."),
            ("이벤트 기획자", "행사를 기획하고 현장에서 운영합니다."),
            ("스포츠 지도자", "사람들에게 스포츠와 운동을 지도합니다.")
        ]
    },

    "ESFP": {
        "description": "밝고 사교적이며 사람들과 함께 활동하는 것을 좋아합니다.",
        "keywords": "☀️ 긍정성 · 🗣️ 소통 · 🎉 활력",
        "jobs": [
            ("방송인", "사람들과 소통하고 자신의 개성을 표현합니다."),
            ("이벤트 기획자", "사람들이 즐길 수 있는 행사를 만듭니다."),
            ("서비스 기획자", "사람들에게 좋은 경험을 제공하는 방법을 고민합니다.")
        ]
    },

    "ENFP": {
        "description": "창의적이고 새로운 가능성을 찾으며 사람들과 활발하게 소통합니다.",
        "keywords": "✨ 창의성 · 🚀 가능성 · 🗣️ 소통",
        "jobs": [
            ("마케팅 기획자", "아이디어를 활용하여 제품과 서비스를 알립니다."),
            ("콘텐츠 크리에이터", "자신의 아이디어를 콘텐츠로 표현합니다."),
            ("광고기획자", "창의적인 광고와 캠페인을 기획합니다.")
        ]
    },

    "ENTP": {
        "description": "새로운 아이디어를 탐구하고 기존 방식에 질문을 던지는 것을 좋아합니다.",
        "keywords": "💡 아이디어 · 🧠 토론 · 🚀 도전",
        "jobs": [
            ("창업가", "새로운 아이디어를 사업이나 서비스로 발전시킵니다."),
            ("전략기획자", "문제를 분석하고 새로운 전략을 만듭니다."),
            ("제품기획자", "사용자의 필요를 분석하여 제품을 기획합니다.")
        ]
    },

    "ESTJ": {
        "description": "목표를 명확하게 세우고 체계적으로 관리하며 책임감 있게 행동합니다.",
        "keywords": "🎯 목표지향 · 📋 관리력 · 🤝 리더십",
        "jobs": [
            ("프로젝트 관리자", "일정과 목표를 관리하고 팀을 조정합니다."),
            ("경영관리자", "조직의 업무와 인력을 효율적으로 관리합니다."),
            ("공무원", "규정과 절차에 따라 업무를 수행합니다.")
        ]
    },

    "ESFJ": {
        "description": "사람들과 협력하는 것을 좋아하고 주변 사람을 잘 배려합니다.",
        "keywords": "🤝 협력 · ❤️ 배려 · 🗣️ 소통",
        "jobs": [
            ("교사", "학생들과 소통하고 성장을 돕습니다."),
            ("인사담당자", "조직 구성원과 소통하고 인사 업무를 담당합니다."),
            ("사회복지사", "사람들의 어려움을 이해하고 도움을 연결합니다.")
        ]
    },

    "ENFJ": {
        "description": "사람들의 성장을 돕는 것을 좋아하고 소통과 협력을 중요하게 생각합니다.",
        "keywords": "❤️ 공감 · 🌱 성장 · 👥 리더십",
        "jobs": [
            ("교사", "학생들의 가능성을 발견하고 성장을 돕습니다."),
            ("상담사", "사람들의 이야기를 듣고 문제 해결을 돕습니다."),
            ("HR 전문가", "사람들의 성장과 조직 내 협력을 돕습니다.")
        ]
    },

    "ENTJ": {
        "description": "목표를 세우고 사람과 자원을 효율적으로 활용하는 것을 좋아합니다.",
        "keywords": "🎯 목표 · ♟ 전략 · 👑 리더십",
        "jobs": [
            ("경영자", "조직의 목표를 설정하고 자원을 관리합니다."),
            ("경영컨설턴트", "기업의 문제를 분석하고 전략을 제안합니다."),
            ("프로젝트 관리자", "사람과 업무를 조율하여 목표를 달성합니다.")
        ]
    }
}


# ============================================================
# 📝 질문
# ============================================================

questions = [
    {
        "q": "사람들과 함께 놀거나 활동하면 에너지가 생긴다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "EI"
    },
    {
        "q": "새로운 사람을 만나면 먼저 말을 거는 편이다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "EI"
    },
    {
        "q": "혼자 조용히 보내는 시간이 꼭 필요하다.",
        "a": "아니다",
        "b": "그렇다",
        "type": "EI"
    },

    {
        "q": "새로운 아이디어나 가능성을 생각하는 것을 좋아한다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "SN"
    },
    {
        "q": "구체적인 사실보다 상상이나 아이디어에 더 관심이 간다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "SN"
    },
    {
        "q": "설명할 때 구체적인 사례가 있는 것이 더 좋다.",
        "a": "아니다",
        "b": "그렇다",
        "type": "SN"
    },

    {
        "q": "결정할 때 논리와 근거를 중요하게 생각한다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "TF"
    },
    {
        "q": "친구에게 조언할 때 현실적인 해결책을 먼저 생각한다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "TF"
    },
    {
        "q": "다른 사람의 감정을 고려하여 결정을 내리는 편이다.",
        "a": "아니다",
        "b": "그렇다",
        "type": "TF"
    },

    {
        "q": "미리 계획을 세워두는 것이 편하다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "JP"
    },
    {
        "q": "할 일을 미리 끝내놓으면 마음이 편하다.",
        "a": "그렇다",
        "b": "아니다",
        "type": "JP"
    },
    {
        "q": "계획보다 그때그때 상황에 맞게 행동하는 것이 편하다.",
        "a": "아니다",
        "b": "그렇다",
        "type": "JP"
    }
]


# ============================================================
# 🏠 상단
# ============================================================

st.title("🧭 MBTI CAREER LAB")

st.write(
    "### 나의 성향을 발견하고, 어울리는 진로를 탐색해 보세요."
)

st.caption(
    "청소년을 위한 간단한 진로 탐색 프로그램"
)

st.divider()


# ============================================================
# 🌟 소개
# ============================================================

intro1, intro2, intro3 = st.columns(3)

with intro1:
    st.metric(
        "검사 문항",
        "12개"
    )

with intro2:
    st.metric(
        "MBTI 유형",
        "16가지"
    )

with intro3:
    st.metric(
        "추천 직업",
        "3가지"
    )


st.info(
    "💡 이 검사는 자신의 성향을 알아보고 진로를 탐색하기 위한 "
    "간단한 참고용 검사입니다."
)


# ============================================================
# 🔍 검사
# ============================================================

st.header("🔍 STEP 1  나의 성향 검사")

st.write(
    "각 질문을 읽고 나에게 더 가까운 답을 선택해 주세요."
)

st.progress(
    0.0,
    text="검사 준비 완료"
)


answers = []

for i, question in enumerate(questions):

    st.subheader(
        f"{i + 1:02d}. {question['q']}"
    )

    answer = st.radio(
        "선택",
        [
            question["a"],
            "중간",
            question["b"]
        ],
        key=f"q_{i}",
        label_visibility="collapsed"
    )

    answers.append(answer)

    # 진행률
    progress = (i + 1) / len(questions)

    st.progress(
        progress,
        text=f"검사 진행률 {int(progress * 100)}%"
    )


# ============================================================
# 🎯 결과 버튼
# ============================================================

st.divider()

st.header("🎯 STEP 2  나의 결과 확인")

start = st.button(
    "✨ 내 MBTI 결과 보기",
    use_container_width=True
)


# ============================================================
# 결과
# ============================================================

if start:

    scores = {
        "E": 0,
        "I": 0,
        "S": 0,
        "N": 0,
        "T": 0,
        "F": 0,
        "J": 0,
        "P": 0
    }

    # 점수 계산
    for i, answer in enumerate(answers):

        q = questions[i]

        if answer == "중간":
            continue

        q_type = q["type"]

        if q_type == "EI":

            if answer == q["a"]:
                scores["E"] += 1
            else:
                scores["I"] += 1

        elif q_type == "SN":

            if answer == q["a"]:
                scores["N"] += 1
            else:
                scores["S"] += 1

        elif q_type == "TF":

            if answer == q["a"]:
                scores["T"] += 1
            else:
                scores["F"] += 1

        elif q_type == "JP":

            if answer == q["a"]:
                scores["J"] += 1
            else:
                scores["P"] += 1


    # MBTI 결정
    mbti = ""

    mbti += "E" if scores["E"] >= scores["I"] else "I"
    mbti += "S" if scores["S"] >= scores["N"] else "N"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"


    data = mbti_data[mbti]


    # ========================================================
    # 🎉 결과 헤더
    # ========================================================

    st.divider()

    st.success(
        f"🎉 검사 완료! 당신의 예상 MBTI는 **{mbti}** 입니다."
    )

    st.header(
        f"🧠 {mbti}"
    )

    st.subheader(
        data["keywords"]
    )

    st.write(
        data["description"]
    )


    # ========================================================
    # 📊 성향 대시보드
    # ========================================================

    st.header("📊 성향 결과")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        if scores["E"] >= scores["I"]:
            st.metric(
                "외향 / 내향",
                "E",
                f"{scores['E']} : {scores['I']}"
            )
        else:
            st.metric(
                "외향 / 내향",
                "I",
                f"{scores['E']} : {scores['I']}"
            )

    with c2:

        if scores["S"] >= scores["N"]:
            st.metric(
                "감각 / 직관",
                "S",
                f"{scores['S']} : {scores['N']}"
            )
        else:
            st.metric(
                "감각 / 직관",
                "N",
                f"{scores['S']} : {scores['N']}"
            )

    with c3:

        if scores["T"] >= scores["F"]:
            st.metric(
                "사고 / 감정",
                "T",
                f"{scores['T']} : {scores['F']}"
            )
        else:
            st.metric(
                "사고 / 감정",
                "F",
                f"{scores['T']} : {scores['F']}"
            )

    with c4:

        if scores["J"] >= scores["P"]:
            st.metric(
                "판단 / 인식",
                "J",
                f"{scores['J']} : {scores['P']}"
            )
        else:
            st.metric(
                "판단 / 인식",
                "P",
                f"{scores['J']} : {scores['P']}"
            )


    # ========================================================
    # 📈 성향 막대
    # ========================================================

    st.subheader("성향별 점수")

    st.write("E")
    st.progress(
        scores["E"] / 3,
        text=f"E {scores['E']}점"
    )

    st.write("I")
    st.progress(
        scores["I"] / 3,
        text=f"I {scores['I']}점"
    )

    st.write("S")
    st.progress(
        scores["S"] / 3,
        text=f"S {scores['S']}점"
    )

    st.write("N")
    st.progress(
        scores["N"] / 3,
        text=f"N {scores['N']}점"
    )


    # ========================================================
    # 💼 추천 직업
    # ========================================================

    st.divider()

    st.header("💼 나에게 어울리는 직업 TOP 3")

    jobs = data["jobs"]

    job1, job2, job3 = st.columns(3)

    with job1:

        st.info("🥇 추천 직업 1")

        st.subheader(
            jobs[0][0]
        )

        st.write(
            jobs[0][1]
        )

    with job2:

        st.info("🥈 추천 직업 2")

        st.subheader(
            jobs[1][0]
        )

        st.write(
            jobs[1][1]
        )

    with job3:

        st.info("🥉 추천 직업 3")

        st.subheader(
            jobs[2][0]
        )

        st.write(
            jobs[2][1]
        )


    # ========================================================
    # 🌱 상담 메시지
    # ========================================================

    st.divider()

    st.header("🌱 나에게 맞는 진로 탐색 방법")

    st.success(
        f"""
        **{mbti}**의 성향을 참고하여 직업을 탐색해 보세요.

        추천된 직업 중 마음에 드는 직업이 있다면
        실제 업무 내용, 필요한 역량, 관련 학과와 진학 경로를
        추가로 조사해 보는 것이 좋습니다.
        """
    )


    # ========================================================
    # ✅ 체크리스트
    # ========================================================

    st.header("✅ 다음 단계 체크리스트")

    check1 = st.checkbox(
        "관심 있는 직업의 실제 업무를 찾아봤어요."
    )

    check2 = st.checkbox(
        "관련 학과와 필요한 능력을 조사했어요."
    )

    check3 = st.checkbox(
        "관련 활동이나 체험을 해보고 싶어요."
    )

    check4 = st.checkbox(
        "선생님 또는 보호자와 진로에 대해 이야기했어요."
    )

    if check1 and check2 and check3 and check4:

        st.balloons()

        st.success(
            "🎉 훌륭해요! 적극적으로 진로를 탐색하고 있습니다."
        )


    # ========================================================
    # ⚠️ 안내
    # ========================================================

    st.warning(
        """
        ⚠️ **중요한 안내**

        이 프로그램의 결과는 진로를 결정하는 절대적인 기준이 아닙니다.

        MBTI는 여러 진로 탐색 방법 중 하나의 참고 자료로 활용하고,
        자신의 흥미, 경험, 가치관, 능력 등을 함께 고려하는 것이 좋습니다.
        """
    )


# ============================================================
# 🧭 하단
# ============================================================

st.divider()

st.caption(
    "🧭 MBTI CAREER LAB  |  청소년 진로 탐색 프로그램"
)

st.caption(
    "※ 간단한 성향 기반 참고용 검사입니다."
)
