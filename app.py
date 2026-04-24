"""Interface Streamlit — LLM Commentaire (Premier League 2023/24).

Design d'après `design_handoff_llm_commentaire/`.
Lancer : `streamlit run app.py`
"""
from __future__ import annotations

import streamlit as st

from src.storage import load_matches
from src.ui.detail import render_detail
from src.ui.monitoring import render_monitoring
from src.ui.overview import render_overview
from src.ui.theme import base_css, theme as theme_fn


def main() -> None:
    st.set_page_config(
        page_title="LLM Commentaire — Premier League",
        page_icon="⚽",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Dark mode persistent (session state)
    if "dark" not in st.session_state:
        st.session_state.dark = False

    with st.sidebar:
        st.markdown(
            '<div style="font-family:Instrument Serif, Georgia, serif;font-size:24px;'
            'line-height:1;padding-top:8px">LLM Commentaire</div>'
            '<div style="font-family:IBM Plex Mono, monospace;font-size:10px;'
            'text-transform:uppercase;letter-spacing:0.14em;opacity:0.6;margin-top:4px">'
            'Premier League 2023/24</div>',
            unsafe_allow_html=True,
        )
        st.markdown("---")

        # Toggle dark mode
        cols = st.columns([1, 1])
        with cols[0]:
            if st.button("☀ Clair", use_container_width=True, disabled=not st.session_state.dark):
                st.session_state.dark = False
                st.rerun()
        with cols[1]:
            if st.button("☾ Sombre", use_container_width=True, disabled=st.session_state.dark):
                st.session_state.dark = True
                st.rerun()

        st.markdown("---")

        # Navigation principale
        current_view = st.query_params.get("view", "")
        is_detail = "match" in st.query_params
        is_monitoring = current_view == "monitoring"

        if st.button(
            "Corpus",
            use_container_width=True,
            disabled=(not is_detail and not is_monitoring),
        ):
            st.query_params.clear()
            st.rerun()
        if st.button(
            "Monitoring · tokens",
            use_container_width=True,
            disabled=is_monitoring,
        ):
            st.query_params.clear()
            st.query_params["view"] = "monitoring"
            st.rerun()

        st.markdown(
            '<div style="position:absolute;bottom:24px;left:16px;right:16px;'
            'font-family:IBM Plex Mono, monospace;font-size:9px;'
            'text-transform:uppercase;letter-spacing:0.1em;opacity:0.5">'
            'v0.1 · design preview</div>',
            unsafe_allow_html=True,
        )

    theme = theme_fn(st.session_state.dark)
    st.markdown(base_css(st.session_state.dark), unsafe_allow_html=True)

    matches = load_matches()

    # Routing par query param
    view = st.query_params.get("view", "")
    selected_id = st.query_params.get("match")

    if view == "monitoring":
        render_monitoring(theme)
    elif selected_id and selected_id in matches:
        render_detail(matches[selected_id], theme)
    else:
        if selected_id:
            st.warning(f"Match {selected_id} introuvable — retour au corpus.")
        render_overview(matches, theme)


if __name__ == "__main__":
    main()
