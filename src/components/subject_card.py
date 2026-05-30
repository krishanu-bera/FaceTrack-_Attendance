from html import escape

import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    safe_name = escape(str(name))
    safe_code = escape(str(code))
    safe_section = escape(str(section))

    html = f"""
        <div class="subject-card">
            <h3>{safe_name}</h3>
            <p>Code: <span>{safe_code}</span> | Section: {safe_section}</p>
        """

    if stats:
        html += '<div class="subject-card-stats">'
        for icon, label, value in stats:
            html += (
                "<div>"
                f"{escape(str(icon))} <b>{escape(str(value))}</b> {escape(str(label))}"
                "</div>"
            )
        html += "</div>"

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
