import streamlit as st

# 페이지 설정
st.set_page_config(page_title="Sally System: Business Augmentation", page_icon="🧠")

st.title("🧠 Sally System: 조현영 전용 비즈니스 증강 도구")
st.markdown("---")

# 1. 사이드바: 조현영님 데이터 입력 (기본값 세팅됨)
st.sidebar.header("1. 셀리 프로필 (Decode)")
name = st.sidebar.text_input("이름", "조현영")
strengths = st.sidebar.multiselect("강점 (MSB3)", 
                                   ["공감과 소통", "탐구와 학습", "창의와 혁신", "분석과 전략", "실행과 몰입"],
                                   ["공감과 소통", "탐구와 학습", "창의와 혁신"])
behavior = st.sidebar.selectbox("행동 유형 (ACTS8)", 
                                ["마음 연결자", "아이디어 실행자", "전략적 설계자"])
stress_level = st.sidebar.slider("현재 스트레스 대처력 (MB6)", 0, 100, 62)

# 2. 메인 화면: 업무 상황 입력 (Align)
st.subheader("2. 현재 직면한 과제 (Task Context)")
task_type = st.selectbox("어떤 업무인가요?", 
                         ["새로운 기업 제안서 작성", "중요한 미팅/발표", "새로운 콘텐츠 기획", "거절 메일 보내기"])
difficulty = st.radio("업무 난이도(심리적 부담)", ["상 (High)", "중 (Medium)", "하 (Low)"])

# 3. 증강 버튼 (Augment)
if st.button("셀리 시스템으로 업무 증강하기 ✨"):
    st.markdown("---")
    st.subheader(f"📢 {name}님을 위한 맞춤형 전략 리포트")
    
    # 로직 처리 (간소화된 버전)
    if stress_level < 65 and difficulty == "상 (High)":
        st.error("⚠️ [멘탈 경고] 현재 스트레스 대처 점수가 낮아 번아웃 위험이 있습니다.")
        st.info("👉 **AI 처방:** 지금 당장 완벽하게 하려 하지 마세요. AI에게 초안 작성을 시키고, 30분 산책 후 검토하세요.")
    else:
        st.success("✅ [멘탈 상태] 도전을 위한 에너지가 충분합니다!")

    st.markdown("### 💡 강점 기반 실행 가이드")
    
    if "공감과 소통" in strengths and task_type == "새로운 기업 제안서 작성":
        st.write(f"""
        **당신의 무기:** {strengths[0]} 
        * **전략:** 딱딱한 제안서 대신, 담당자의 고민에 공감하는 '편지 형식'의 서문을 추가하세요.
        * **AI 활용:** "최근 이 기업의 신년사에서 강조한 '직원들의 고충' 키워드 3가지를 뽑아줘"라고 AI에게 시키세요.
        """)
    elif "창의와 혁신" in strengths and task_type == "새로운 콘텐츠 기획":
        st.write(f"""
        **당신의 무기:** {strengths[2]}
        * **전략:** 기존에 없던 방식을 시도하세요. 텍스트보다는 영상이나 인터랙티브한 도구를 써보세요.
        * **AI 활용:** "이 주제와 전혀 상관없는 분야(예: 요리, 건축)에서 영감을 얻을 수 있는 메타포를 5개 찾아줘"라고 하세요.
        """)
    else:
        st.write("선택하신 업무와 강점에 맞춰 최적의 경로를 계산 중입니다... (일반적 조언: 강점을 활용해 즐겁게 일하세요!)")

    st.markdown("---")
    st.caption("Powered by Sally System & Gemini")
