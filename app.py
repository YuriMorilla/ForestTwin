"""
ForestTwin AI — ponto de entrada da aplicação Streamlit.

Configura a página, aplica o tema visual global e renderiza o Dashboard
principal. As demais páginas ficam em pages/ e são carregadas
automaticamente pela navegação multipage do Streamlit.
"""

import streamlit as st

from utils.config import APP_NAME, APP_ICON
from utils.theme import aplicar_tema
from components.sidebar import render_sidebar_brand
from components.dashboard_view import render_dashboard

st.set_page_config(
    page_title=f"{APP_NAME} — Dashboard",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

aplicar_tema()
render_sidebar_brand()
render_dashboard()
