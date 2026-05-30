import streamlit as st


def style_background_home():
    st.markdown(
        """
        <style>
            .stApp {
                background: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color:#E0E3FF !important;
                padding:2.5rem !important;
                border-radius: 8px !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
            .stApp {
                background: #E0E3FF !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top:1.5rem !important;
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }

            h3, h4, p {
                font-family: 'Outfit', sans-serif;
            }

            button {
                border-radius: 8px !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button[kind="secondary"] {
                background-color: #EB459E !important;
            }

            button[kind="tertiary"] {
                background-color: black !important;
            }

            button:hover {
                transform: scale(1.03);
            }

            .subject-card {
                background:white;
                border-left: 8px solid #EB459E;
                padding: 25px;
                border-radius: 8px;
                border: 1px solid black;
                margin-bottom: 12px;
            }

            .subject-card h3 {
                margin: 0;
                color: #1e293b;
                font-size: 1.5rem;
            }

            .subject-card p {
                color:#64748b;
                margin:10px 0;
            }

            .subject-card span {
                background:#E0E3FF;
                color:#5865F2;
                padding:2px 8px;
                border-radius:5px;
            }

            .subject-card-stats {
                display:flex;
                gap:8px;
                flex-wrap:wrap;
            }

            .subject-card-stats div {
                background: #FDECF5;
                padding:5px 12px;
                border-radius:8px;
                font-size:0.9rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
