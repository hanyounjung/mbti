import streamlit as st

st.set_page_config(
    page_title="MBTI 진로 & 포켓몬 추천",
    page_icon="✨",
    layout="centered"
)

mbti_data = {
    "ISTJ": {
        "pokemon": ("이상해씨", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png"),
        "personality": "성실하고 책임감이 강하며 규칙을 잘 지키는 꼼꼼한 타입",
        "careers": [
            ("공무원 / 행정 전문가", "행정학과, 법학과, 경영학과", "정확하고 책임감 있게 일을 처리하는 사람"),
            ("회계사 / 세무사", "회계학과, 세무학과, 경제학과", "숫자와 규칙을 꼼꼼하게 다루는 사람")
        ]
    },
    "ISFJ": {
        "pokemon": ("럭키", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/113.png"),
        "personality": "따뜻하고 배려심이 많으며 주변 사람을 잘 챙기는 타입",
        "careers": [
            ("간호사 / 보건교사", "간호학과, 보건학과", "사람을 돕는 데 보람을 느끼는 사람"),
            ("사회복지사", "사회복지학과, 아동복지학과", "공감 능력이 뛰어나고 책임감 있는 사람")
        ]
    },
    "INFJ": {
        "pokemon": ("뮤", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/151.png"),
        "personality": "깊이 생각하고 사람의 마음을 잘 이해하는 이상주의자 타입",
        "careers": [
            ("상담심리사", "심리학과, 상담학과", "다른 사람의 고민을 진심으로 들어주는 사람"),
            ("작가 / 콘텐츠 기획자", "문예창작학과, 미디어학과", "생각과 감정을 글이나 콘텐츠로 표현하는 사람")
        ]
    },
    "INTJ": {
        "pokemon": ("뮤츠", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/150.png"),
        "personality": "전략적이고 독립적이며 미래를 설계하는 타입",
        "careers": [
            ("AI 개발자", "컴퓨터공학과, 인공지능학과", "논리적으로 문제를 해결하는 사람"),
            ("전략 컨설턴트", "경영학과, 경제학과", "큰 그림을 보고 계획을 세우는 사람")
        ]
    },
    "ISTP": {
        "pokemon": ("스라크", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/123.png"),
        "personality": "손재주가 좋고 문제 해결력이 뛰어난 실전형 타입",
        "careers": [
            ("기계공학자", "기계공학과, 로봇공학과", "직접 만들고 고치는 것을 좋아하는 사람"),
            ("드론 / 로봇 엔지니어", "로봇공학과, 전자공학과", "기술 장비를 다루는 데 흥미가 있는 사람")
        ]
    },
    "ISFP": {
        "pokemon": ("이브이", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/133.png"),
        "personality": "감각적이고 자유로우며 예술적 표현을 좋아하는 타입",
        "careers": [
            ("디자이너", "시각디자인학과, 산업디자인학과", "감각과 창의력이 뛰어난 사람"),
            ("뷰티 아티스트", "미용학과, 뷰티디자인학과", "사람을 아름답게 꾸미는 데 관심 있는 사람")
        ]
    },
    "INFP": {
        "pokemon": ("지라치", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/385.png"),
        "personality": "상상력이 풍부하고 가치관이 뚜렷한 감성형 타입",
        "careers": [
            ("작가 / 웹툰 작가", "문예창작학과, 만화애니메이션학과", "자신만의 세계를 표현하는 사람"),
            ("예술치료사", "심리학과, 예술치료학과", "예술과 공감을 통해 사람을 돕는 사람")
        ]
    },
    "INTP": {
        "pokemon": ("후딘", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/65.png"),
        "personality": "호기심이 많고 분석을 좋아하는 탐구형 타입",
        "careers": [
            ("데이터 과학자", "데이터사이언스학과, 통계학과", "자료를 분석하고 의미를 찾는 사람"),
            ("소프트웨어 개발자", "컴퓨터공학과, 소프트웨어학과", "논리적으로 코드를 짜는 사람")
        ]
    },
    "ESTP": {
        "pokemon": ("리자몽", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/6.png"),
        "personality": "활동적이고 도전을 즐기는 에너지 넘치는 타입",
        "careers": [
            ("스포츠 트레이너", "체육학과, 스포츠과학과", "몸을 움직이고 사람을 이끄는 사람"),
            ("마케팅 기획자", "광고홍보학과, 경영학과", "트렌드를 빠르게 읽고 실행하는 사람")
        ]
    },
    "ESFP": {
        "pokemon": ("피카츄", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"),
        "personality": "밝고 사교적이며 분위기를 즐겁게 만드는 타입",
        "careers": [
            ("방송인 / 크리에이터", "방송영상학과, 미디어학과", "사람들 앞에서 표현하는 것을 좋아하는 사람"),
            ("이벤트 기획자", "관광경영학과, 이벤트학과", "즐거운 경험을 만드는 데 관심 있는 사람")
        ]
    },
    "ENFP": {
        "pokemon": ("꼬부기", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/7.png"),
        "personality": "아이디어가 많고 사람들과 어울리는 것을 좋아하는 타입",
        "careers": [
            ("광고 기획자", "광고홍보학과, 미디어커뮤니케이션학과", "창의적인 아이디어를 잘 내는 사람"),
            ("진로 상담가", "교육학과, 심리학과", "사람의 가능성을 발견하는 데 관심 있는 사람")
        ]
    },
    "ENTP": {
        "pokemon": ("나옹", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/52.png"),
        "personality": "말솜씨가 좋고 새로운 아이디어를 즐기는 토론형 타입",
        "careers": [
            ("창업가", "경영학과, 창업학과", "새로운 서비스를 만들고 도전하는 사람"),
            ("변호사", "법학과, 정치외교학과", "논리적으로 말하고 설득하는 사람")
        ]
    },
    "ESTJ": {
        "pokemon": ("거북왕", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/9.png"),
        "personality": "현실적이고 추진력이 강한 리더형 타입",
        "careers": [
            ("경영 관리자", "경영학과, 행정학과", "조직을 체계적으로 이끄는 사람"),
            ("군인 / 경찰", "군사학과, 경찰행정학과", "규칙과 책임감을 중요하게 생각하는 사람")
        ]
    },
    "ESFJ": {
        "pokemon": ("푸린", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/39.png"),
        "personality": "친절하고 협력적이며 사람들과 잘 어울리는 타입",
        "careers": [
            ("교사", "교육학과, 유아교육과, 교과교육학과", "학생을 이해하고 도와주는 사람"),
            ("항공 승무원", "항공서비스학과, 관광학과", "사람을 편안하게 응대하는 사람")
        ]
    },
    "ENFJ": {
        "pokemon": ("라프라스", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/131.png"),
        "personality": "사람을 이끌고 성장시키는 따뜻한 리더형 타입",
        "careers": [
            ("교사 / 교육 기획자", "교육학과, 청소년지도학과", "다른 사람의 성장을 돕는 사람"),
            ("홍보 전문가", "광고홍보학과, 커뮤니케이션학과", "사람들과 소통하고 메시지를 전달하는 사람")
        ]
    },
    "ENTJ": {
        "pokemon": ("망나뇽", "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/149.png"),
        "personality": "목표 지향적이고 리더십이 강한 전략가 타입",
        "careers": [
            ("기업 CEO / 경영자", "경영학과, 경제학과", "큰 목표를 세우고 사람들을 이끄는 사람"),
            ("프로젝트 매니저", "산업공학과, 경영정보학과", "계획을 세우고 실행을 관리하는 사람")
        ]
    }
}

st.title("✨ MBTI 진로 & 포켓몬 추천 앱")
st.write("나의 MBTI를 고르면 어울리는 진로와 닮은 포켓몬을 추천해줄게요! 🎮")

mbti = st.selectbox("👇 MBTI를 선택하세요", list(mbti_data.keys()))

data = mbti_data[mbti]
pokemon_name, pokemon_img = data["pokemon"]

st.divider()

st.subheader(f"🌟 {mbti} 유형의 특징")
st.success(data["personality"])

st.subheader("🎮 닮은 포켓몬")
col1, col2 = st.columns([1, 2])

with col1:
    st.image(pokemon_img, width=180)

with col2:
    st.markdown(f"### {pokemon_name}")
    st.write(f"💬 **{pokemon_name}처럼 {data['personality']}이에요!**")
    st.write("나만의 강점을 잘 살리면 멋진 진로를 찾을 수 있어요 😊")

st.divider()

st.subheader("🚀 추천 진로 2가지")

for i, career in enumerate(data["careers"], start=1):
    job, major, fit = career
    with st.container():
        st.markdown(f"### {i}. {job}")
        st.write(f"🎓 **추천 학과:** {major}")
        st.write(f"💡 **어울리는 사람:** {fit}")
        st.write("---")

st.info("※ MBTI는 진로를 정하는 참고 자료일 뿐이에요. 가장 중요한 건 내가 좋아하는 것, 잘하는 것, 해보고 싶은 것을 직접 탐색하는 거예요! 🌱")
