import streamlit as st

from app_utils import apply_kids_style


st.set_page_config(page_title="규칙 탐험대!", page_icon="🧭", layout="wide")
apply_kids_style()

st.title("🧭 규칙 탐험대!")
st.markdown("### 숨겨진 규칙을 찾아 나만의 규칙도 만들어 보자!")

activities = [
    ("표 채우기", "🔢", "숫자 사이의 규칙을 찾아 빈칸을 채워요!", "pages/1_표_채우기.py"),
    ("규칙 찾기", "🍎", "반복되는 그림의 순서를 찾아요!", "pages/2_규칙_찾기.py"),
    ("도형 칠하기", "🔷", "도형에 칠해진 색의 규칙을 찾아요!", "pages/3_도형_칠하기.py"),
    ("시간표 채우기", "🚌", "출발 시간표에서 간격을 찾아요!", "pages/4_시각표_채우기.py"),
    ("나만의 규칙 만들기", "🎨", "내가 생각한 규칙으로 문제를 만들어요!", "pages/5_나만의_규칙_만들기.py"),
]

for row in range(0, 5, 3):
    cols = st.columns(3)
    for col, (name, icon, description, page) in zip(cols, activities[row:row + 3]):
        with col:
            st.markdown(
                f'<div class="kid-card"><div class="kid-icon">{icon}</div>'
                f'<h3>{name}</h3><p>{description}</p></div>',
                unsafe_allow_html=True,
            )
            st.page_link(page, label=f"{name} 시작", use_container_width=True)
