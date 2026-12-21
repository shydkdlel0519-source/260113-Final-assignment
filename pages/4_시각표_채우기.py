import random

import streamlit as st

from app_utils import apply_kids_style, back_to_main, hint, nope, ok, progress

st.set_page_config(page_title="시간표 채우기", page_icon="🚌", layout="wide")
apply_kids_style()
back_to_main()
st.title("🚌 시간표 채우기")
progress("time")

for key, default in {"time_streak": 0, "time_stage": 1, "time_solved": False,
                     "time_problem": None}.items():
    if key not in st.session_state:
        st.session_state[key] = default


def fmt(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def make_problem(stage):
    interval = 60 if stage == 1 else 30 if stage == 2 else 10
    start = random.choice([480, 540, 600, 660])
    count = 5
    times = [start + interval * i for i in range(count)]
    if times[-1] >= 1440:
        start = 480
        times = [start + interval * i for i in range(count)]
    blank = random.randint(1, count - 1)
    return {"interval": interval, "times": times, "blank": blank, "answer": times[blank],
            "vehicle": random.choice(["버스", "배", "비행기"]),
            "destination": random.choice(["서울", "제주", "섬마을"])}


if st.button("초기화", use_container_width=True):
    st.session_state.time_stage = 1
    st.session_state.time_streak = 0
    st.session_state.time_solved = False
    st.session_state.time_problem = None
    st.rerun()


if st.session_state.time_problem is None:
    st.session_state.time_problem = make_problem(st.session_state.time_stage)

problem = st.session_state.time_problem
vehicle_icon = {"버스": "🚌", "배": "⛴️", "비행기": "✈️"}[problem["vehicle"]]
st.subheader(f"{problem['destination']}행 {problem['vehicle']} 시간표")
st.markdown(f"### {vehicle_icon} 출발 시각")

headers = st.columns(len(problem["times"]))
for i, col in enumerate(headers):
    with col:
        if i == problem["blank"]:
            st.markdown(
                '<div style="height:82px;border:5px dashed #64748b;border-radius:16px;'
                'text-align:center;font-size:2rem;line-height:72px">?</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div style="height:82px;background:#eef4ff;border:3px solid #7898e8;border-radius:16px;'
                f'text-align:center;font-size:clamp(1.1rem,2.5vw,2rem);line-height:72px;font-weight:800">'
                f'{fmt(problem["times"][i])}</div>',
                unsafe_allow_html=True,
            )

options = sorted(set([problem["answer"], problem["answer"] + problem["interval"],
                      problem["answer"] - problem["interval"], problem["answer"] + 60]))
options = [x for x in options if 0 <= x < 1440]
selected = st.radio("빈칸의 시각을 선택하세요", [fmt(x) for x in options],
                    horizontal=True)

if st.button("정답 확인", type="primary", use_container_width=True):
    if selected == fmt(problem["answer"]):
        ok("정답이에요! 시간표를 완성했어요.")
        st.session_state.time_solved = True
    else:
        nope("다시 시간 차이를 살펴볼까요?")
        hint("앞의 출발 시각과 다음 출발 시각은 몇 분 차이일까?")

if st.session_state.time_solved:
    st.markdown("**완성된 시간표**")
    st.markdown(" → ".join(fmt(x) for x in problem["times"]))
    if st.button("다음 문제", use_container_width=True):
        st.session_state.time_streak += 1
        st.session_state.time_stage = min(3, st.session_state.time_stage + 1)
        st.session_state.time_problem = make_problem(st.session_state.time_stage)
        st.session_state.time_solved = False
        st.rerun()
