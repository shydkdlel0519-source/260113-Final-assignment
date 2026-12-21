import random

import streamlit as st

from app_utils import apply_kids_style, back_to_main, hint, nope, ok, progress

st.set_page_config(page_title="도형 칠하기", page_icon="🔷", layout="wide")
apply_kids_style()
back_to_main()
st.title("🔷 도형 칠하기")
progress("shape")

for key, default in {
    "shape_streak": 0,
    "shape_stage": 1,
    "shape_solved": False,
    "shape_fills": [None, None, None, None],
    "shape_problem": None,
    "shape_selected": "빨강",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


COLORS = {"빨강": "#ef4444", "파랑": "#3b82f6", "노랑": "#facc15", "초록": "#22c55e"}
SHAPE_NAMES = ["사각형", "원", "삼각형"]


def make_problem(stage):
    shape = SHAPE_NAMES[(stage - 1) % len(SHAPE_NAMES)]
    if stage in (1, 3, 5):
        kind = "clockwise" if stage in (1, 5) else "counterclockwise"
        start = random.randint(0, 3)
        sequence = [0, 1, 2, 3] if kind == "clockwise" else [0, 3, 2, 1]
        return {
            "kind": kind,
            "shape": shape,
            "sequence": sequence,
            "start": start,
            "target": sequence[(start + 3) % 4],
        }

    kinds = ("alternating", "alternating")
    first = random.choice(["빨강", "파랑"])
    second = "파랑" if first == "빨강" else "빨강"
    return {
        "kind": kinds[0],
        "shape": shape,
        "sequence": [first, second, first, second],
        "target": [second, first, second, first],
    }


if st.button("초기화", use_container_width=True):
    st.session_state.shape_stage = 1
    st.session_state.shape_streak = 0
    st.session_state.shape_solved = False
    st.session_state.shape_fills = [None, None, None, None]
    st.session_state.shape_problem = None
    st.session_state.shape_selected = "빨강"
    st.rerun()

if st.session_state.shape_problem is None:
    st.session_state.shape_problem = make_problem(st.session_state.shape_stage)

problem = st.session_state.shape_problem
shape = problem["shape"]

if problem["kind"] == "alternating":
    st.subheader("앞의 도형을 보고 마지막 도형도 같은 색 순서로 칠해요")
    st.caption("빨강, 파랑이 번갈아 나오는 규칙이에요.")
else:
    direction = "시계 방향" if problem["kind"] == "clockwise" else "반시계 방향"
    st.subheader(f"앞의 도형을 보고 마지막 도형에 한 칸을 {direction}으로 칠해요")
    st.caption(f"색칠한 칸이 {direction}으로 한 칸씩 움직여요.")

available_colors = ["빨강", "파랑"] if problem["kind"] == "alternating" else ["빨강"]
if st.session_state.shape_selected not in available_colors:
    st.session_state.shape_selected = available_colors[0]
selected_color = st.radio("칠할 색", available_colors, horizontal=True,
                          index=available_colors.index(st.session_state.shape_selected))
st.session_state.shape_selected = selected_color


def face_style(index, fill, size=150):
    background = COLORS.get(fill, "#ffffff")
    return (
        f'<div style="background:{background};border:2px solid #334155;'
        f'box-sizing:border-box"></div>'
    )


def draw_shape(title, fills):
    clip = ""
    radius = "12px"
    if shape == "원":
        radius = "50%"
    elif shape == "삼각형":
        clip = "clip-path:polygon(50% 0,100% 100%,0 100%);"
    faces = "".join(face_style(i, fills[i]) for i in range(4))
    st.markdown(f"**{title}**")
    st.markdown(
        '<div style="display:grid;grid-template-columns:1fr 1fr;width:150px;height:150px;'
        f'margin:8px auto;border:4px solid #334155;border-radius:{radius};'
        f'overflow:hidden;{clip}">'
        f'{faces}</div>',
        unsafe_allow_html=True,
    )


panels = st.columns(4)

if problem["kind"] == "alternating":
    example_patterns = [
        problem["sequence"],
        [problem["sequence"][1], problem["sequence"][0], problem["sequence"][1], problem["sequence"][0]],
        problem["sequence"],
        problem["target"],
    ]
else:
    sequence = problem["sequence"]
    start = problem["start"]
    # Three examples show the next moving position; the target is one step farther.
    example_patterns = []
    for i in range(3):
        fills = [None, None, None, None]
        fills[sequence[(start + i) % 4]] = "빨강"
        example_patterns.append(fills)
    target_pattern = [None, None, None, None]
    target_pattern[problem["target"]] = "빨강"
    example_patterns.append(target_pattern)

with panels[0]:
    draw_shape("예시 1", example_patterns[0])
with panels[1]:
    draw_shape("예시 2", example_patterns[1])
with panels[2]:
    draw_shape("예시 3", example_patterns[2])
with panels[3]:
    st.markdown("**내 도형**")
    for row in range(2):
        cols = st.columns(2)
        for col in range(2):
            face = row * 2 + col
            fill = st.session_state.shape_fills[face]
            label = "빈칸" if fill is None else fill
            with cols[col]:
                if st.button(label, key=f"shape_face_{face}", use_container_width=True):
                    if problem["kind"] == "alternating":
                        if st.session_state.shape_fills[face] == selected_color:
                            st.session_state.shape_fills[face] = None
                        else:
                            st.session_state.shape_fills[face] = selected_color
                    else:
                        if st.session_state.shape_fills[face] == "빨강":
                            st.session_state.shape_fills[face] = None
                        else:
                            st.session_state.shape_fills[face] = "빨강"
                    st.rerun()

if st.button("정답 확인", type="primary", use_container_width=True):
    if problem["kind"] == "alternating":
        correct = st.session_state.shape_fills == problem["target"]
    else:
        correct = (
            st.session_state.shape_fills[problem["target"]] == "빨강"
            and sum(fill == "빨강" for fill in st.session_state.shape_fills) == 1
            and all(fill is None for i, fill in enumerate(st.session_state.shape_fills) if i != problem["target"])
        )

    if correct:
        ok("정답이에요! 도형의 규칙을 잘 찾았어요.")
        st.session_state.shape_solved = True
    else:
        nope("다시 한 번 앞의 도형들을 살펴볼까요?")
        if problem["kind"] == "alternating":
            hint("빨강과 파랑이 어떤 순서로 번갈아 나오는지 살펴보자!")
        else:
            hint("색칠한 칸이 어느 방향으로 한 칸씩 움직이는지 살펴보자!")

if st.session_state.shape_solved:
    if st.button("다음 문제", use_container_width=True):
        st.session_state.shape_streak += 1
        st.session_state.shape_stage = min(6, st.session_state.shape_stage + 1)
        st.session_state.shape_fills = [None, None, None, None]
        st.session_state.shape_solved = False
        st.session_state.shape_problem = make_problem(st.session_state.shape_stage)
        st.rerun()
