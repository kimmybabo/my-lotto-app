import streamlit as st
import random

# 페이지 설정
st.set_page_config(page_title="소영네 행운 로또", page_icon="🍀")

# CSS 스타일 적용
st.markdown("""
<style>
body {
    background-color: #f0f8ff;  /* 연한 파란색 배경 */
}
.stTitle {
    color: #ff4500;  /* 주황색 제목 */
    text-align: center;
    font-size: 36px;
}
.stButton>button {
    background-color: #32cd32;  /* 라임 그린 버튼 */
    color: white;
    font-size: 18px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 제목
st.title('🍀 소영네 행운 로또 💰')

# 버튼
if st.button('오늘의 번호 뽑기 🎲'):
    numbers = random.sample(range(1, 46), 6)
    numbers.sort()
    st.balloons()  # 풍선 효과
    
    # 번호를 예쁜 상자에 표시
    st.markdown(f"""
    <div style="background-color: #ffffff; border: 3px solid #ff4500; border-radius: 15px; padding: 20px; text-align: center; font-size: 28px; font-weight: bold; color: #ff4500;">
        🎉 로또 번호: {' '.join(map(str, numbers))} 🎉
    </div>
    """, unsafe_allow_html=True)
