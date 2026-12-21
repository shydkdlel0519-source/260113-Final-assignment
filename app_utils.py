import html

import streamlit as st


def apply_kids_style():
    st.markdown(
        """
        <style>
        .stApp { background: #fffef8; }
        .block-container { max-width: 1100px; padding-top: 1.5rem; }
        .stApp, .stApp p, .stApp span, .stApp label,
        [data-testid="stMarkdownContainer"], [data-testid="stCaptionContainer"] {
            color: #172033 !important;
        }
        h1, h2, h3 { color: #172033 !important; }
        p, label, button { font-size: 1.08rem !important; }
        .stButton > button,
        .stButton > button[kind="primary"],
        .stButton > button[kind="secondary"] {
            background: #172033 !important;
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            border: 2px solid #172033 !important;
        }
        .stButton > button:hover,
        .stButton > button[kind="primary"]:hover,
        .stButton > button[kind="secondary"]:hover {
            background: #ffffff !important;
            color: #172033 !important;
            -webkit-text-fill-color: #172033 !important;
            border: 2px solid #172033 !important;
        }
        .stButton > button:hover * { color: #172033 !important; }
        [data-baseweb="radio"] label, [data-baseweb="checkbox"] label,
        [data-baseweb="select"] span, [data-baseweb="input"] input,
        [data-baseweb="textarea"] textarea {
            color: #172033 !important;
            -webkit-text-fill-color: #172033 !important;
        }
        [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
            color: #172033 !important;
        }
        .kid-card {
            background: white; border: 3px solid #dfe7ff; border-radius: 24px;
            padding: 18px; text-align: center; box-shadow: 0 5px 0 #dfe7ff;
            color: #172033;
            min-height: 230px;
            height: 230px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .kid-card h3, .kid-card p { color: #172033 !important; }
        .kid-icon { font-size: 3.2rem; line-height: 1.1; }
        .progress-box {
            display: inline-block; background: #eef4ff; border-radius: 16px;
            padding: 8px 14px; margin: 4px 8px 12px 0; color: #172033;
            font-weight: 700;
        }
        .feedback-ok { background: #dcfce7; border: 3px solid #22c55e; border-radius: 18px; padding: 16px; color:#166534; font-size:1.25rem; }
        .feedback-no { background: #fee2e2; border: 3px solid #ef4444; border-radius: 18px; padding: 16px; color:#991b1b; font-size:1.25rem; }
        .hint-box { background: #fff7cc; border: 3px solid #f5bd00; border-radius: 18px; padding: 14px; color:#6b4e00; }
        .pattern-set { display:inline-block; border:4px solid #ef4444; border-radius:16px; padding:8px; margin:4px; }
        .stButton > button { min-height: 58px; border-radius: 16px; font-weight: 700; }
        [data-testid="stNumberInput"] input {
            height: 64px !important;
            font-size: 1.8rem !important;
            text-align: center;
        }
        [data-testid="stNumberInput"] {
            min-height: 64px;
        }
        [data-testid="stVerticalBlock"][data-st-key="shape_target"] {
            width: 150px;
            height: 150px;
            margin: 8px auto;
            padding: 8px;
            border: 4px solid #334155;
            border-radius: 12px;
            overflow: hidden;
        }
        [data-testid="stVerticalBlock"][data-st-key="shape_target"].circle {
            border-radius: 50%;
        }
        [data-testid="stRadio"] [role="radiogroup"] label {
            min-height: 64px;
            align-items: center;
            border: 2px solid #7898e8;
            border-radius: 14px;
            padding: 12px 18px;
            margin: 4px;
            font-size: 1.35rem !important;
        }
        div[data-testid="column"] { padding: 2px; }
        [data-testid="stSidebar"] {
            background: #172033 !important;
        }
        [data-testid="stSidebar"], [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span, [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] a, [data-testid="stSidebar"] svg {
            color: #ffffff !important;
            fill: #ffffff !important;
        }
        @media print {
          [data-testid="stSidebar"], [data-testid="stToolbar"], header, footer,
          .stButton, .no-print { display:none !important; }
          .stApp { background:white; }
          .block-container { max-width:none; padding:0; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def progress(activity):
    state = st.session_state
    stage = state.get(f"{activity}_stage", 1)
    streak = state.get(f"{activity}_streak", 0)
    st.markdown(
        f'<span class="progress-box">현재 단계: {stage}단계</span>'
        f'<span class="progress-box">연속 정답: {streak}개</span>',
        unsafe_allow_html=True,
    )


def back_to_main():
    st.page_link("streamlit_app.py", label="🏠 시작 화면으로 돌아가기")


def ok(message):
    st.markdown(f'<div class="feedback-ok">✅ {html.escape(message)}</div>', unsafe_allow_html=True)


def nope(message):
    st.markdown(f'<div class="feedback-no">❌ {html.escape(message)}</div>', unsafe_allow_html=True)


def hint(message):
    st.markdown(f'<div class="hint-box">💡 힌트: {html.escape(message)}</div>', unsafe_allow_html=True)
