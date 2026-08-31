import streamlit as st

# ============================================================
# 🧭 MBTI 진로 탐색 프로그램
# 청소년 진로 탐색용
# Streamlit 기본 기능만 사용
# 별도 라이브러리 설치 필요 없음
# pages 폴더 사용 없음
# ============================================================


# ============================================================
# ⚙️ 페이지 설정
# ============================================================

st.set_page_config(
    page_title="MBTI 진로 탐색",
    page_icon="🧭",
    layout="wide"
)


# ============================================================
# 🎨 CSS 디자인
# ============================================================

st.markdown("""
<style>

/* =========================
   전체 배경
========================= */

.stApp {
    background: linear-gradient(
        180deg,
        #f5f7ff 0%,
        #ffffff 45%,
        #f7f9ff 100%
    );
}


/* =========================
   메인 제목
========================= */

.main-title {
    text-align: center;
    font-size: 44px;
    font-weight: 800;
    color: #25304a;
    margin-top: 10px;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: #68738a;
    margin-bottom: 30px;
}


/* =========================
   안내 카드
========================= */

.info-card {
    background: white;
    padding: 24px;
    border-radius: 20px;
    border: 1px solid #e8ebf4;
    box-shadow: 0 5px 20px rgba(40, 50, 90, 0.06);
    margin-bottom: 20px;
}


/* =========================
   섹션 제목
========================= */

.section-title {
    font-size: 28px;
    font-weight: 800;
    color: #25304a;
    margin-top: 30px;
    margin-bottom: 18px;
}


/* =========================
   MBTI 결과
========================= */

.mbti-result {
    background: linear-gradient(
        135deg,
        #667eea,
        #764ba2
    );
    color: white;
    padding: 32px;
    border-radius: 24px;
    text-align: center;
    margin: 20px 0 30px 0;
    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.25);
}

.mbti-name {
    font-size: 46px;
    font-weight: 900;
    margin-bottom: 8px;
}

.mbti-description {
    font-size: 18px;
    line-height: 1.7;
}


/* =========================
   직업 카드
========================= */

.job-card {
    background: white;
    padding: 26px;
    border-radius: 20px;
    border: 1px solid #e7eaf2;
    min-height: 220px;
    height: 100%;
    box-shadow: 0 6px 20px rgba(40, 50, 90, 0.07);
    transition: 0.2s;
}

.job-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 28px rgba(40, 50, 90, 0.12);
}

.job-number {
    font-size: 14px;
    font-weight: 800;
    color: #667eea;
    margin-bottom: 8px;
}

.job-title {
    font-size: 25px;
    font-weight: 800;
    color: #252b3d;
    margin-bottom: 12px;
}

.job-description {
    font-size: 15px;
    color: #68738a;
    line-height: 1.8;
}


/* =========================
   TIP 카드
========================= */

.tip-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #e7eaf2;
    min-height: 150px;
    box-shadow: 0 5px 18px rgba(40, 50, 90, 0.05);
}

.tip-title {
    font-size: 19px;
    font-weight: 800;
    color: #29324a;
    margin-bottom: 8px;
}

.tip-text {
    font-size: 14px;
    line-height: 1.7;
    color: #68738a;
}


/* =========================
   중요 안내
========================= */

.notice {
    background: #f1f4ff;
    border-left: 5px solid #667eea;
    padding: 20px;
    border-radius: 12px;
    color: #4d5870;
    line-height: 1.8;
    margin-top: 25px;
}


/* =========================
   푸터
========================= */

.footer {
    text-align: center;
    color: #8a92a5;
    font-size: 13px;
    padding: 40px 0 15px 0;
}


/* =========================
   Streamlit Selectbox
========================= */

div[data-baseweb="select"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 🧠 MBTI 데이터
# ============================================================

mbti_data = {

    "ISTJ": {
        "description": "책임감이 강하고 꼼꼼하며 계획적으로 일을 처리하는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "회계사",
                "숫자와 자료를 정확하게 관리하고 체계적으로 분석하는 능력을 활용할 수 있습니다."
            ),
            (
                "공무원",
                "규칙과 절차를 중요하게 생각하고 책임감 있게 업무를 수행하는 특성과 잘 맞을 수 있습니다."
            ),
            (
                "품질관리원",
                "제품이나 서비스의 기준을 확인하고 문제를 체계적으로 찾아내는 업무입니다."
            )
        ]
    },

    "ISFJ": {
        "description": "주변 사람을 세심하게 배려하며 책임감 있고 성실하게 행동하는 유형입니다.",
        "jobs": [
            (
                "간호사",
                "사람을 돕고 세심하게 관찰하며 책임감 있게 업무를 수행하는 능력을 활용할 수 있습니다."
            ),
            (
                "사회복지사",
                "다른 사람의 어려움을 이해하고 필요한 도움을 제공하는 능력을 활용할 수 있습니다."
            ),
            (
                "교사",
                "학생들을 세심하게 관찰하고 안정적인 환경에서 성장하도록 돕는 직업입니다."
            )
        ]
    },

    "INFJ": {
        "description": "사람을 깊이 이해하고 의미 있는 목표를 추구하며 자신의 생각을 발전시키는 유형입니다.",
        "jobs": [
            (
                "상담사",
                "사람의 이야기를 경청하고 상대방의 문제 해결을 돕는 능력을 활용할 수 있습니다."
            ),
            (
                "작가",
                "자신의 생각과 가치관을 글이나 콘텐츠를 통해 표현할 수 있습니다."
            ),
            (
                "교육기획자",
                "사람들의 성장과 학습을 돕는 프로그램을 기획하는 직업입니다."
            )
        ]
    },

    "INTJ": {
        "description": "논리적으로 생각하고 장기적인 계획을 세우며 복잡한 문제를 해결하는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "데이터 분석가",
                "데이터를 분석하여 문제의 원인을 찾고 합리적인 결론을 도출하는 직업입니다."
            ),
            (
                "소프트웨어 개발자",
                "논리적인 사고와 문제 해결 능력을 활용하여 프로그램을 만드는 직업입니다."
            ),
            (
                "연구원",
                "관심 있는 분야를 깊이 탐구하고 새로운 지식을 만들어내는 직업입니다."
            )
        ]
    },

    "ISTP": {
        "description": "문제를 직접 해결하고 실제적인 방법을 찾아내는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "기계공학 기술자",
                "기계의 원리를 이해하고 실제적인 문제를 해결하는 능력을 활용할 수 있습니다."
            ),
            (
                "정비사",
                "기계나 장비의 문제를 직접 확인하고 해결하는 직업입니다."
            ),
            (
                "개발자",
                "논리적인 사고와 실험적인 문제 해결 능력을 활용할 수 있습니다."
            )
        ]
    },

    "ISFP": {
        "description": "감각이 섬세하고 자신의 가치관을 중요하게 생각하며 유연하게 행동하는 유형입니다.",
        "jobs": [
            (
                "디자이너",
                "색과 형태 등 시각적인 요소를 활용하여 자신의 아이디어를 표현할 수 있습니다."
            ),
            (
                "사진작가",
                "자신만의 시각으로 주변의 모습을 관찰하고 표현하는 직업입니다."
            ),
            (
                "플로리스트",
                "식물과 공간을 활용해 아름다운 분위기를 만드는 직업입니다."
            )
        ]
    },

    "INFP": {
        "description": "상상력이 풍부하고 자신의 가치관을 중요하게 생각하며 다른 사람의 감정을 잘 이해하는 유형입니다.",
        "jobs": [
            (
                "작가",
                "풍부한 상상력과 자신의 생각을 글로 표현하는 능력을 활용할 수 있습니다."
            ),
            (
                "콘텐츠 기획자",
                "새로운 아이디어를 생각하고 사람들에게 전달할 콘텐츠를 만드는 직업입니다."
            ),
            (
                "상담사",
                "다른 사람의 이야기를 공감하고 이해하는 능력을 활용할 수 있습니다."
            )
        ]
    },

    "INTP": {
        "description": "호기심이 많고 논리적으로 분석하며 새로운 아이디어를 탐구하는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "연구원",
                "새로운 현상을 탐구하고 원리를 분석하는 능력을 활용할 수 있습니다."
            ),
            (
                "프로그래머",
                "논리적인 사고를 바탕으로 복잡한 문제를 해결할 수 있습니다."
            ),
            (
                "데이터 과학자",
                "데이터에서 의미 있는 패턴을 찾고 새로운 정보를 발견하는 직업입니다."
            )
        ]
    },

    "ESTP": {
        "description": "활동적이고 현실적인 문제에 빠르게 대응하며 새로운 경험을 즐기는 유형입니다.",
        "jobs": [
            (
                "영업 전문가",
                "사람들과 직접 소통하고 상황에 맞게 빠르게 대응하는 능력을 활용할 수 있습니다."
            ),
            (
                "이벤트 기획자",
                "현장에서 다양한 상황에 대응하면서 행사를 운영하는 직업입니다."
            ),
            (
                "스포츠 지도자",
                "활동적인 환경에서 사람들에게 운동과 스포츠를 지도하는 직업입니다."
            )
        ]
    },

    "ESFP": {
        "description": "밝고 사교적이며 사람들과 함께 활동하는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "방송인",
                "사람들과 소통하고 자신의 개성과 아이디어를 표현하는 직업입니다."
            ),
            (
                "이벤트 기획자",
                "사람들이 즐길 수 있는 행사와 프로그램을 기획하는 직업입니다."
            ),
            (
                "서비스 기획자",
                "사람들의 필요를 파악하고 좋은 경험을 제공하는 방법을 고민하는 직업입니다."
            )
        ]
    },

    "ENFP": {
        "description": "창의적이고 새로운 가능성을 찾는 것을 좋아하며 사람들과 활발하게 소통하는 유형입니다.",
        "jobs": [
            (
                "마케팅 기획자",
                "새로운 아이디어를 활용해 사람들에게 제품이나 서비스를 효과적으로 알리는 직업입니다."
            ),
            (
                "콘텐츠 크리에이터",
                "자신만의 아이디어와 개성을 다양한 콘텐츠로 표현할 수 있습니다."
            ),
            (
                "광고기획자",
                "창의적인 아이디어를 활용해 광고와 캠페인을 기획하는 직업입니다."
            )
        ]
    },

    "ENTP": {
        "description": "새로운 아이디어를 탐구하고 기존의 방식에 질문을 던지며 다양한 가능성을 생각하는 유형입니다.",
        "jobs": [
            (
                "창업가",
                "새로운 아이디어를 실제 사업이나 서비스로 발전시키는 직업입니다."
            ),
            (
                "전략기획자",
                "문제를 분석하고 새로운 전략과 해결 방법을 만들어내는 직업입니다."
            ),
            (
                "제품기획자",
                "사용자의 필요를 분석하고 새로운 제품이나 서비스를 기획합니다."
            )
        ]
    },

    "ESTJ": {
        "description": "목표를 명확하게 세우고 체계적으로 일을 관리하며 책임감 있게 행동하는 유형입니다.",
        "jobs": [
            (
                "프로젝트 관리자",
                "목표와 일정을 관리하고 팀이 효율적으로 움직이도록 조정하는 직업입니다."
            ),
            (
                "경영관리자",
                "조직의 업무와 인력을 효율적으로 관리하는 직업입니다."
            ),
            (
                "공무원",
                "규정과 절차에 따라 조직적인 업무를 수행하는 직업입니다."
            )
        ]
    },

    "ESFJ": {
        "description": "사람들과 협력하는 것을 좋아하고 주변 사람을 배려하며 조직적인 활동을 중요하게 생각하는 유형입니다.",
        "jobs": [
            (
                "교사",
                "학생들과 소통하고 학습과 성장을 돕는 직업입니다."
            ),
            (
                "인사담당자",
                "조직 구성원과 소통하고 채용과 조직문화를 관리하는 직업입니다."
            ),
            (
                "사회복지사",
                "사람들의 어려움을 이해하고 필요한 도움을 연결하는 직업입니다."
            )
        ]
    },

    "ENFJ": {
        "description": "사람들의 성장을 돕는 것을 좋아하고 소통과 협력을 중요하게 생각하는 유형입니다.",
        "jobs": [
            (
                "교사",
                "학생들의 가능성을 발견하고 성장할 수 있도록 돕는 직업입니다."
            ),
            (
                "상담사",
                "사람들의 이야기를 듣고 스스로 문제를 해결하도록 돕는 직업입니다."
            ),
            (
                "HR 전문가",
                "사람들의 역량을 발전시키고 조직 내 협력을 돕는 직업입니다."
            )
        ]
    },

    "ENTJ": {
        "description": "목표를 세우고 사람과 자원을 효율적으로 활용하여 결과를 만들어내는 것을 좋아하는 유형입니다.",
        "jobs": [
            (
                "경영자",
                "조직의 목표를 설정하고 사람과 자원을 관리하는 직업입니다."
            ),
            (
                "경영컨설턴트",
                "기업의 문제를 분석하고 더 나은 전략을 제안하는 직업입니다."
            ),
            (
                "프로젝트 관리자",
                "여러 사람과 업무를 조율하여 프로젝트의 목표를 달성하는 직업입니다."
            )
        ]
    }
}


# ============================================================
# 🖼️ 메인 이미지
# ============================================================

st.image(
    "https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=1600&q=80",
    use_container_width=True
)


# ============================================================
# 🏠 메인 화면
# ============================================================

st.markdown(
    '<div class="main-title">🧭 MBTI 진로 탐색</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">나의 성향을 알아보고 다양한 직업을 탐색해 보세요.</div>',
    unsafe_allow_html=True
)


# ============================================================
# 📖 프로그램 소개
# ============================================================

st.markdown("""
<div class="info-card">

<h3>🌱 나에게 어울리는 진로는 무엇일까?</h3>

<p>
고등학생 시기는 앞으로 어떤 분야를 공부하고 어떤 일을 할지
다양하게 탐색해 보는 중요한 시기입니다.
</p>

<p>
이 프로그램에서는 <strong>MBTI 성향을 바탕으로 탐색해 볼 만한 직업 3가지</strong>를
간단하게 추천합니다.
</p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# 🧠 MBTI 선택
# ============================================================

st.markdown(
    '<div class="section-title">🧠 나의 MBTI를 선택해 주세요</div>',
    unsafe_allow_html=True
)

mbti_list = list(mbti_data.keys())

selected_mbti = st.selectbox(
    "MBTI 유형",
    mbti_list,
    index=0
)


# ============================================================
# 📊 MBTI 결과
# ============================================================

data = mbti_data[selected_mbti]

st.markdown(
    f"""
    <div class="mbti-result">

        <div class="mbti-name">
            {selected_mbti}
        </div>

        <div class="mbti-description">
            {data["description"]}
        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 💼 추천 직업 TOP 3
# ============================================================

st.markdown(
    '<div class="section-title">💼 추천 직업 TOP 3</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

columns = [col1, col2, col3]

job_icons = [
    "🔎",
    "💡",
    "🚀"
]


for i, (job, description) in enumerate(data["jobs"]):

    with columns[i]:

        st.markdown(
            f"""
            <div class="job-card">

                <div class="job-number">
                    {job_icons[i]} 추천 직업 {i + 1}
                </div>

                <div class="job-title">
                    {job}
                </div>

                <div class="job-description">
                    {description}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# 🌟 진로 탐색 TIP
# ============================================================

st.markdown(
    '<div class="section-title">🌟 진로 탐색 TIP</div>',
    unsafe_allow_html=True
)

tip1, tip2, tip3 = st.columns(3)


with tip1:

    st.markdown("""
    <div class="tip-card">

        <div class="tip-title">
            🔍 직접 조사하기
        </div>

        <div class="tip-text">
            관심 있는 직업의 실제 업무와 필요한 역량,
            근무 환경 등을 직접 찾아보세요.
        </div>

    </div>
    """, unsafe_allow_html=True)


with tip2:

    st.markdown("""
    <div class="tip-card">

        <div class="tip-title">
            🧪 경험해 보기
        </div>

        <div class="tip-text">
            동아리, 프로젝트, 독서, 체험활동 등을 통해
            관심 분야를 직접 경험해 보세요.
        </div>

    </div>
    """, unsafe_allow_html=True)


with tip3:

    st.markdown("""
    <div class="tip-card">

        <div class="tip-title">
            🗣️ 이야기해 보기
        </div>

        <div class="tip-text">
            선생님, 보호자, 진로상담 선생님 등과
            자신의 관심 분야에 대해 이야기해 보세요.
        </div>

    </div>
    """, unsafe_allow_html=True)


# ============================================================
# ✅ 진로 탐색 체크리스트
# ============================================================

st.markdown(
    '<div class="section-title">✅ 나의 진로 탐색 체크리스트</div>',
    unsafe_allow_html=True
)

check1 = st.checkbox(
    "내가 좋아하는 활동을 3가지 이상 적어 보았다."
)

check2 = st.checkbox(
    "관심 있는 직업의 실제 업무를 조사해 보았다."
)

check3 = st.checkbox(
    "관심 있는 분야를 직접 경험해 보았다."
)

check4 = st.checkbox(
    "선생님이나 보호자와 진로에 대해 이야기해 보았다."
)


if check1 and check2 and check3 and check4:

    st.success(
        "🎉 좋아요! 다양한 방법으로 진로를 탐색하고 있어요."
    )


# ============================================================
# ⚠️ 중요한 안내
# ============================================================

st.markdown("""
<div class="notice">

<strong>💡 꼭 기억하세요!</strong>

<br><br>

MBTI는 자신의 성향을 이해하고 진로를 탐색하는 데
활용할 수 있는 하나의 참고 자료입니다.

<br><br>

<strong>MBTI만으로 자신의 진로가 결정되는 것은 아닙니다.</strong>

<br><br>

실제 진로를 결정할 때에는 관심 분야, 학습 경험,
가치관, 능력, 직업 정보, 실제 경험 등을 함께 고려하는 것이 좋습니다.

</div>
""", unsafe_allow_html=True)


# ============================================================
# 🔄 다른 MBTI 탐색 안내
# ============================================================

st.markdown("---")

st.markdown("""
<div style="text-align: center; padding: 15px;">

<h3>🧭 다른 MBTI도 탐색해 보세요!</h3>

<p style="color:#68738a;">
위의 MBTI 선택 메뉴에서 다른 유형을 선택하면
추천 직업과 설명이 바로 변경됩니다.
</p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# 📌 Footer
# ============================================================

st.markdown("""
<div class="footer">

🧭 MBTI 진로 탐색 프로그램

<br>

청소년 진로 탐색을 위한 참고용 프로그램

</div>
""", unsafe_allow_html=True)
