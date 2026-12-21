import html
import streamlit as st
import streamlit.components.v1 as components

from app_utils import apply_kids_style, back_to_main

st.set_page_config(page_title="나만의 규칙 만들기", page_icon="🎨", layout="wide")
apply_kids_style()
back_to_main()
st.title("🎨 나만의 규칙 만들기")

tab_table, tab_pattern, tab_time = st.tabs(
    ["표 채우기", "규칙 찾기", "시간표 채우기"])

with tab_table:
    st.subheader("표 채우기 문제 만들기")
    size = st.selectbox("표 크기", [3, 4, 5], key="creator_table_size")
    operation = st.radio("규칙", ["덧셈", "뺄셈"], horizontal=True)
    start = st.number_input("처음 숫자", 1, 30, 1)
    step = st.number_input("늘어나거나 줄어드는 수", 1, 10, 1)
    positions = [f"{r + 1}-{c + 1}" for r in range(size) for c in range(size)]
    blanks = st.multiselect("빈칸 위치 (행-열)", positions, default=positions[:1])
    blank_set = set(blanks)
    preview = st.container(key="creator_preview_table")
    with preview:
        st.markdown("### 미리보기")
        for r in range(size):
            cols = st.columns(size)
            for c, col in enumerate(cols):
                value = start + step * (r + c) if operation == "덧셈" else start - step * (r + c)
                with col:
                    text = "□" if f"{r + 1}-{c + 1}" in blank_set else str(value)
                    st.markdown(
                        f'<div style="text-align:center;font-size:1.7rem;border:3px solid #7898e8;'
                        f'border-radius:12px;padding:10px;background:white">{text}</div>',
                        unsafe_allow_html=True,
                    )

with tab_pattern:
    st.subheader("규칙 찾기 문제 만들기")
    icon_options = {"사과": "🍎", "바나나": "🍌", "자동차": "🚗", "별": "⭐",
                    "하트": "❤️", "동물": "🐶", "꽃": "🌸"}
    if "creator_pattern" not in st.session_state:
        st.session_state.creator_pattern = []
    for name, icon in icon_options.items():
        if st.button(f"{icon} {name}", key=f"add_pattern_{name}"):
            st.session_state.creator_pattern.append(icon)
            st.rerun()
    c1, c2 = st.columns(2)
    if c1.button("마지막 그림 삭제"):
        if st.session_state.creator_pattern:
            st.session_state.creator_pattern.pop()
            st.rerun()
    if c2.button("모두 지우기"):
        st.session_state.creator_pattern = []
        st.rerun()
    preview = st.container(key="creator_preview_pattern")
    with preview:
        st.markdown("### 미리보기")
        st.markdown("### 만든 순서")
        st.markdown(
            '<div style="font-size:3.2rem;text-align:center">'
            + "".join(st.session_state.creator_pattern)
            + (" □" if st.session_state.creator_pattern else "")
            + "</div>",
            unsafe_allow_html=True,
        )

with tab_time:
    st.subheader("시간표 채우기 문제 만들기")
    vehicle = st.selectbox("이동수단", ["버스", "배", "비행기"])
    destination = st.text_input("행선지", "서울")
    count = st.slider("시간표 항목 수", 3, 6, 5)
    start_text = st.text_input("첫 출발 시각 (시:분)", "09:00")
    interval = st.selectbox("시간 간격(분)", [60, 30, 10])
    try:
        hour, minute = [int(x) for x in start_text.split(":")]
        start_minutes = hour * 60 + minute
        times = [start_minutes + interval * i for i in range(count)]
        valid = 0 <= hour < 24 and 0 <= minute < 60 and times[-1] < 1440
    except (ValueError, IndexError):
        valid = False
        times = []
    if valid:
        blank_index = st.selectbox("출력할 빈칸", range(count), format_func=lambda i: f"{i + 1}번째 칸")
        vehicle_icon = {"버스": "🚌", "배": "⛴️", "비행기": "✈️"}[vehicle]
        preview = st.container(key="creator_preview_time")
        with preview:
            st.markdown("### 미리보기")
            st.markdown(f"### {vehicle_icon} 출발 시각")
            st.subheader(f"{destination}행 {vehicle} 시간표")

            headers = st.columns(count)
            for i, col in enumerate(headers):
                with col:
                    if i == blank_index:
                        st.markdown(
                            '<div style="height:82px;border:5px dashed #64748b;border-radius:16px;'
                            'text-align:center;font-size:2rem;line-height:72px">?</div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f'<div style="height:82px;background:#eef4ff;border:3px solid #7898e8;border-radius:16px;'
                            f'text-align:center;font-size:clamp(1.1rem,2.5vw,2rem);line-height:72px;font-weight:800">'
                            f'{(times[i] // 60):02d}:{(times[i] % 60):02d}</div>',
                            unsafe_allow_html=True,
                        )

        st.markdown("### 출력용 미리보기")
        st.markdown(" → ".join(
            "□" if i == blank_index else f"{(x // 60):02d}:{(x % 60):02d}"
            for i, x in enumerate(times)
        ))
    else:
        st.warning("첫 시각을 올바르게 입력하거나 자정을 넘지 않게 항목 수를 줄여 주세요.")

st.markdown("---")
st.subheader("친구와 나눌 문제")
st.markdown(
    '<div class="no-print">위에서 만든 규칙을 확인한 뒤 아래 버튼으로 인쇄할 수 있어요.</div>',
    unsafe_allow_html=True,
)
components.html(
    """
    <button id="print-preview"
      style="font-size:20px;padding:14px 24px;border-radius:14px;border:0;background:#2563eb;color:white;">
      🖨️ 출력하기
    </button>
    <script>
    document.getElementById("print-preview").onclick = function () {
      const parentDoc = window.parent.document;
      const tabs = [...parentDoc.querySelectorAll('[role="tab"]')];
      const activeIndex = tabs.findIndex(tab => tab.getAttribute("aria-selected") === "true");
      const panels = [...parentDoc.querySelectorAll('[role="tabpanel"]')];
      const activePanel = panels[activeIndex] || panels.find(panel => getComputedStyle(panel).display !== "none");
      if (!activePanel) return;

      const keys = ["creator_preview_table", "creator_preview_pattern", "creator_preview_time"];
      let preview = null;
      for (const key of keys) {
        preview = activePanel.querySelector('[data-st-key="' + key + '"]')
          || activePanel.querySelector(".st-key-" + key);
        if (preview) break;
      }
      if (!preview) {
        alert("현재 탭에 미리보기 문제가 없습니다.");
        return;
      }

      const printWindow = window.open("", "_blank");
      if (!printWindow) return;
      printWindow.document.write(
        "<html><head><title>규칙 탐험대 출력</title><style>"
        + "@page{size:A4 portrait;margin:15mm} "
        + "body{font-family:sans-serif;color:#111827;padding:10mm} "
        + "[data-testid='stColumn']{display:inline-block!important;width:150px!important;vertical-align:top}"
        + "</style></head><body>" + preview.outerHTML + "</body></html>"
      );
      printWindow.document.close();
      printWindow.focus();
      setTimeout(function () { printWindow.print(); }, 300);
    };
    </script>
    """,
    height=90,
)
