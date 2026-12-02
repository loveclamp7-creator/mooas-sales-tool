"""무아스 디자인시스템을 스트림릿 화면에 입히는 파일.

app.py 맨 위 st.set_page_config(...) 바로 아래에서
    from mooas_theme import apply_mooas_theme
    apply_mooas_theme("업무 자동화 도구")
한 줄을 부르면 글꼴 · 색 · 버튼 · 안내 상자 · 왼쪽 메뉴 로고가 바뀝니다.
"""
import streamlit as st

MOOAS_LOGO = "data:image/png;base64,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"

_CSS = r"""
@import url("https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.min.css");

:root { color-scheme: light; }

/* 글꼴 · 자간 · 줄바꿈 */
html, body, .stApp, .stApp * :not(code):not(pre):not([class*="material"]):not([data-testid="stIconMaterial"]) {
  font-family: "Pretendard", -apple-system, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
}
.stApp {
  letter-spacing: -0.03em;
  word-break: keep-all;
  overflow-wrap: break-word;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #1C1C1C;
  background: #FFFFFF;
}
.stApp p, .stApp li { text-wrap: pretty; }
.stApp h1, .stApp h2, .stApp h3 { text-wrap: balance; letter-spacing: -0.03em; }

/* 본문 폭 */
.block-container { max-width: 1280px; padding-top: 56px; padding-bottom: 200px; }

/* 화면 제목 30 / 40 · 700 */
.stApp h1 { font-size: 30px !important; line-height: 40px !important; font-weight: 700 !important; padding: 0 0 8px !important; }
.stApp h2 { font-size: 20px !important; line-height: 28px !important; font-weight: 700 !important; }
.stApp h3 { font-size: 18px !important; line-height: 26px !important; font-weight: 700 !important; }

/* 본문 15 · 설명 13 */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li { font-size: 15px; line-height: 24px; }
.stApp [data-testid="stCaptionContainer"], .stApp small { font-size: 13px !important; line-height: 1.7 !important; color: #716D67 !important; }

/* 폼 라벨 */
.stApp label[data-testid="stWidgetLabel"] p { font-size: 13px !important; font-weight: 600 !important; color: #5A5754 !important; }

/* 왼쪽 메뉴 — 라이트그레이 바탕 · 로고 */
section[data-testid="stSidebar"] { background: #F8F8F9 !important; border-right: 1px solid #E2E2E2; }
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] { padding-top: 8px; }
.mooas-side-brand { display: flex; align-items: center; gap: 10px; padding: 4px 0 24px; }
.mooas-side-brand img { height: 19px; width: auto; display: block; }
.mooas-side-brand .nm { white-space: nowrap; font-size: 17px; font-weight: 700; color: #1C1C1C; letter-spacing: -0.03em; }
section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3 {
  font-size: 17px !important; line-height: 24px !important;
}
section[data-testid="stSidebar"] hr { border-color: #E2E2E2; margin: 20px 0; }
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { font-size: 13px; color: #716D67; }

/* 선택 컨트롤(라디오) — 오렌지가 아니라 브라운그레이 */
.stApp label[data-testid="stRadioOption"] > div > div:first-child { border-color: #B0ADAA !important; }
.stApp label[data-testid="stRadioOption"][data-selected="true"] > div > div:first-child { background: #716D67 !important; border-color: #716D67 !important; }
.stApp label[data-testid="stRadioOption"][data-selected="true"] p { font-weight: 600; color: #1C1C1C; }
.stApp [data-testid="stCheckbox"] [data-selected="true"] > span, .stApp [data-testid="stCheckbox"] input:checked + div { background: #716D67 !important; border-color: #716D67 !important; }

/* 입력칸 · 선택칸 */
.stApp [data-testid="stSelectbox"] [data-baseweb="select"] > div,
.stApp [data-baseweb="select"] > div,
.stApp [data-baseweb="input"],
.stApp [data-baseweb="textarea"] {
  background: #FFFFFF !important; border: 1px solid #E2E2E2 !important; border-radius: 10px !important; min-height: 46px;
}
.stApp [data-baseweb="select"] > div:hover, .stApp [data-baseweb="input"]:hover { border-color: #B0ADAA !important; }
.stApp [data-baseweb="select"] > div:focus-within, .stApp [data-baseweb="input"]:focus-within {
  border-color: #FF6A34 !important; box-shadow: 0 0 0 2px #FF6A3433 !important;
}

/* 버튼 — 주 행동만 오렌지, 나머지는 테두리 */
.stApp button[kind="primary"], .stApp [data-testid="stBaseButton-primary"],
.stApp [data-testid="stDownloadButton"] button[kind="primary"] {
  background: #FF6A34 !important; border: 1px solid #FF6A34 !important; color: #FFFFFF !important;
  border-radius: 10px !important; min-height: 46px; font-size: 17px !important; font-weight: 600 !important; padding: 0 24px !important;
}
.stApp button[kind="primary"]:hover, .stApp [data-testid="stBaseButton-primary"]:hover { background: #E55C28 !important; border-color: #E55C28 !important; }
.stApp button[kind="secondary"], .stApp [data-testid="stBaseButton-secondary"] {
  background: #FFFFFF !important; border: 1px solid #73737359 !important; color: #1C1C1C !important;
  border-radius: 10px !important; min-height: 40px; font-size: 14px !important; font-weight: 600 !important;
}
.stApp button[kind="secondary"]:hover, .stApp [data-testid="stBaseButton-secondary"]:hover { border-color: #716D67 !important; color: #1C1C1C !important; background: #FFFFFF !important; }
.stApp button p { font-weight: inherit !important; font-size: inherit !important; }

/* 안내 상자(st.info) — 파랑 대신 크림 */
.stApp [data-testid="stAlert"] > div,
.stApp [data-testid="stAlertContainer"] {
  background: #F7F2EA !important; border: none !important; border-radius: 12px !important; color: #716D67 !important;
}
.stApp [data-testid="stAlert"] p, .stApp [data-testid="stAlertContainer"] p { color: #5A5754 !important; font-size: 14px !important; line-height: 22px !important; }
.stApp [data-testid="stAlert"] strong, .stApp [data-testid="stAlertContainer"] strong { color: #1C1C1C; }
/* 오류 · 경고 · 성공은 뜻이 있으니 색을 남긴다 */
.stApp [data-testid="stAlertContentError"] p { color: #DC2626 !important; }
.stApp [data-testid="stAlertContentSuccess"] p { color: #144835 !important; }

/* 접는 상자(st.expander) — 1px 선 */
.stApp [data-testid="stExpander"] details { border: 1px solid #E2E2E2 !important; border-radius: 12px !important; background: #FFFFFF; }
.stApp [data-testid="stExpander"] summary { font-size: 15px; font-weight: 600; padding: 14px 18px; }
.stApp [data-testid="stExpander"] summary:hover { color: #1C1C1C; }

/* 본문 안 code — 고정폭 대신 굵기로 */
.stApp [data-testid="stMarkdownContainer"] code {
  font-family: inherit !important; font-weight: 600; letter-spacing: 0; font-variant-numeric: tabular-nums;
  color: #1C1C1C !important; background: #70737C14 !important; border-radius: 6px; padding: 1px 6px; font-size: 0.92em;
}

/* 파일 올리는 자리 — 점선 과녁 */
.stApp [data-testid="stFileUploaderDropzone"] {
  background: #FFFFFF !important; border: 1.5px dashed #B0ADAA !important; border-radius: 12px !important; padding: 20px !important;
}
.stApp [data-testid="stFileUploaderDropzone"]:hover { border-color: #FF6A34 !important; border-style: solid !important; }
.stApp [data-testid="stFileUploaderDropzoneInstructions"] small { color: #716D67 !important; }

/* 표 */
.stApp [data-testid="stDataFrame"], .stApp [data-testid="stTable"] { border: none; }
.stApp table thead th { background: #F8F8F9 !important; font-size: 14px; font-weight: 600; color: #1C1C1C; }
.stApp table td { font-size: 15px; font-variant-numeric: tabular-nums; }

/* 숫자 지표(st.metric) */
.stApp [data-testid="stMetricLabel"] p { font-size: 15px !important; color: #716D67 !important; }
.stApp [data-testid="stMetricValue"] { font-size: 30px !important; font-weight: 700 !important; letter-spacing: -0.01em; font-variant-numeric: tabular-nums; }

/* 구분선 */
.stApp hr { border-color: #EBEBEB !important; }

/* 진행 막대 · 슬라이더 — 오렌지는 행동 버튼 몫 */
.stApp [data-testid="stProgress"] [role="progressbar"] > div > div > div { background: #716D67 !important; }
"""


def apply_mooas_theme(side_title: str | None = None) -> None:
    """무아스 스타일을 넣고, 왼쪽 메뉴 맨 위에 로고 + 화면 이름을 띄웁니다."""
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)
    nm = f'<span class="nm">{side_title}</span>' if side_title else ""
    st.sidebar.markdown(
        f'<div class="mooas-side-brand"><img src="{MOOAS_LOGO}" alt="mooas">{nm}</div>',
        unsafe_allow_html=True,
    )
