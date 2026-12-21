import random

import streamlit as st

from app_utils import apply_kids_style, back_to_main, hint, nope, ok, progress

st.set_page_config(page_title="규칙 찾기", page_icon="🍎", layout="wide")
apply_kids_style()
back_to_main()
st.title("🍎 그림 규칙 찾기")
progress("pattern")

for key, default in {"pattern_streak": 0, "pattern_stage": 1, "pattern_solved": False,
                     "pattern_problem": None}.items():
    if key not in st.session_state:
        st.session_state[key] = default

icons = [("사과", "🍎"), ("바나나", "🍌"), ("자동차", "🚗"), ("별", "⭐"),
         ("하트", "❤️"), ("동물", "🐶"), ("꽃", "🌸")]


def make_problem(stage):
    cycle_len = 2 if stage <= 2 else 3 if stage <= 4 else 4
    chosen = random.sample(icons, cycle_len)
    repeats = 2 if stage <= 3 else 3
    sequence = (chosen * repeats)[:cycle_len * repeats]
    answer = sequence[-1]
    sequence[-1] = None
    candidates = random.sample([x for x in icons if x not in chosen], 2)
    candidates = candidates + [answer]
    random.shuffle(candidates)
    return {"cycle": chosen, "sequence": sequence, "answer": answer,
            "candidates": candidates[:4]}


if st.button("초기화", use_container_width=True):
    st.session_state.pattern_stage = 1
    st.session_state.pattern_streak = 0
    st.session_state.pattern_solved = False
    st.session_state.pattern_problem = None
    st.rerun()


if st.session_state.pattern_problem is None:
    st.session_state.pattern_problem = make_problem(st.session_state.pattern_stage)

problem = st.session_state.pattern_problem
st.subheader("빈칸에는 어떤 그림이 들어갈까요?")

cycle_size = len(problem["cycle"])
sequence = problem["sequence"]
sequence_html = ""
for i, item in enumerate(sequence):
    if item is None:
        sequence_html += (
            '<div style="display:inline-block;width:92px;height:92px;border:5px dashed #64748b;'
            'border-radius:18px;margin:5px;text-align:center;font-size:4.5rem;line-height:82px">?</div>'
        )
    else:
        border = "border:4px solid #ef4444;" if i >= cycle_size * (len(sequence)//cycle_size - 1) and st.session_state.pattern_solved else ""
        sequence_html += (
            f'<div style="display:inline-block;width:92px;height:92px;{border}background:white;'
            f'border-radius:18px;margin:5px;text-align:center;font-size:4.5rem;line-height:82px">'
            f'{item[1]}</div>'
        )
st.markdown(
    f'<div style="display:flex;flex-direction:row;align-items:center;justify-content:flex-start;'
    f'gap:4px;overflow-x:auto;width:100%">{sequence_html}</div>',
    unsafe_allow_html=True,
)

st.markdown("### 그림 후보")
cols = st.columns(4)
selected = None
for i, (col, item) in enumerate(zip(cols, problem["candidates"])):
    with col:
        if st.button(f"{item[1]}\n\n{item[0]}", key=f"pattern_choice_{i}", use_container_width=True):
            selected = item

if selected is not None:
    if selected == problem["answer"]:
        ok("정답이에요! 그림들이 같은 순서로 반복됐어요.")
        st.session_state.pattern_solved = True
    else:
        nope("다시 그림의 순서를 살펴볼까요?")
        hint("처음에 나온 그림들이 어떤 순서로 반복되는지 찾아보자!")

if st.session_state.pattern_solved:
    cycle = "".join(f'<span style="font-size:2.7rem;margin:5px">{x[1]}</span>' for x in problem["cycle"])
    st.markdown(f'<div style="text-align:center"><span class="pattern-set">{cycle}</span></div>',
                unsafe_allow_html=True)
    st.markdown("**규칙 설명:** 이 그림 세트가 반복돼요.")
    if st.button("다음 문제", use_container_width=True):
        st.session_state.pattern_streak += 1
        st.session_state.pattern_stage = min(6, st.session_state.pattern_stage + 1)
        st.session_state.pattern_problem = make_problem(st.session_state.pattern_stage)
        st.session_state.pattern_solved = False
        st.rerun()
