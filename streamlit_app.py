from pathlib import Path

import streamlit as st


EDITOR = Path(__file__).with_name("christmas_tree_web.html")

st.set_page_config(page_title="크리스마스 트리 꾸미기", page_icon="🎄", layout="wide")
st.html("""
<style>
    [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: #0a111c;
    }
    [data-testid="stMainBlockContainer"] {
        box-sizing: border-box;
        width: 100%;
        max-width: none;
        min-width: 0;
        padding: 3rem 0 0;
    }
    iframe[data-testid="stIFrame"] {
        display: block;
        width: 100%;
        max-width: none;
        height: calc(100vh - 3rem);
        height: calc(100dvh - 3rem);
    }
</style>
""")

if EDITOR.is_file():
    st.iframe(EDITOR, width="stretch", height="stretch", tab_index=0)
else:
    st.error("편집기 파일 christmas_tree_web.html을 찾을 수 없습니다.")
