import random

import streamlit as st

from app_utils import apply_kids_style, back_to_main, hint, nope, ok, progress

st.set_page_config(page_title="표 채우기", page_icon="🔢", layout="wide")
apply_kids_style()
back_to_main()
st.title("🔢 표 채우기")
progress("table")

if "table_problem" not in st.session_state:
    st.session_state.table_problem = None
if "table_solved" not in st.session_state:
    st.session_state.table_solved = False
if "table_streak" not in st.session_state:
    st.session_state.table_streak = 0
if "table_stage" not in st.session_state:
    st.session_state.table_stage = 1


def make_problem(stage):
    size = 3 if stage <= 4 else (4 if stage == 5 else 5)
    step = 1 if stage == 1 else 2 if stage == 2 else 3 if stage <= 4 else random.randint(1, 3)
    operation = "subtraction" if stage == 4 or (stage >= 5 and random.random() < .45) else "addition"

    if operation == "addition":
        base = random.randint(1, 5)
        grid = [[base + r * (size + 1) * step + step * c for c in range(size)] for r in range(size)]
    else:
        base = random.randint(12, 50)
        grid = [[base - r * (size + 1) * step - step * c for c in range(size)] for r in range(size)]
    if any(x <= 0 or x > 99 for row in grid for x in row) or len({x for row in grid for x in row}) != size * size:
        return make_problem(stage)

    count = 1 if size == 3 else (2 if size == 4 else 3)
    positions = random.sample([(r, c) for r in range(size) for c in range(size)], count)
    answers = {f"{r}-{c}": grid[r][c] for r, c in positions}
    return {"size": size, "grid": grid, "blanks": positions, "answers": answers,
            "step": step, "operation": operation}


if st.button("초기화", use_container_width=True):
    old_problem = st.session_state.table_problem
    if old_problem:
        for r, c in old_problem["blanks"]:
            st.session_state.pop(f"table_{r}_{c}", None)
    st.session_state.table_stage = 1
    st.session_state.table_streak = 0
    st.session_state.table_solved = False
    st.session_state.table_problem = None
    st.rerun()


if st.session_state.table_problem is None:
    st.session_state.table_problem = make_problem(st.session_state.table_stage)

problem = st.session_state.table_problem
st.subheader("표의 규칙을 찾아 빈칸을 채워 보자!")
st.caption("가로로 숫자가 얼마나 늘어나거나 줄어드는지 살펴보세요.")

grid, size = problem["grid"], problem["size"]
for r in range(size):
    cols = st.columns(size)
    for c, col in enumerate(cols):
        with col:
            if (r, c) in problem["blanks"]:
                st.number_input(
                    f"{r + 1}행 {c + 1}열", min_value=-99, max_value=999, step=1,
                    value=None, key=f"table_{r}_{c}", label_visibility="collapsed",
                )
            else:
                st.markdown(
                    f'<div style="background:#edf4ff;border:3px solid #7898e8;border-radius:14px;'
                    f'text-align:center;font-size:clamp(1.2rem,3vw,2rem);height:64px;line-height:38px;padding:12px;font-weight:800">'
                    f'{grid[r][c]}</div>',
                    unsafe_allow_html=True,
                )

if st.button("정답 확인", type="primary", use_container_width=True):
    guesses = {}
    complete = True
    for r, c in problem["blanks"]:
        value = st.session_state.get(f"table_{r}_{c}")
        if value is None:
            complete = False
        guesses[f"{r}-{c}"] = value
    if not complete:
        nope("아직 비어 있는 칸이 있어요.")
    elif guesses == problem["answers"]:
        ok("규칙을 잘 찾았어요! 정말 잘했어요!")
        st.session_state.table_solved = True
    else:
        nope("다시 한 번 규칙을 찾아볼까요?")
        hint("왼쪽에서 오른쪽으로 숫자가 얼마나 커지거나 작아지는지 살펴볼까?")

if st.session_state.table_solved:
    if st.button("다음 문제", use_container_width=True):
        st.session_state.table_streak += 1
        st.session_state.table_stage = min(6, st.session_state.table_stage + 1)
        old_blanks = st.session_state.table_problem["blanks"]
        for r, c in old_blanks:
            st.session_state.pop(f"table_{r}_{c}", None)
        st.session_state.table_problem = make_problem(st.session_state.table_stage)
        st.session_state.table_solved = False
        st.rerun()
