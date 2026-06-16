import streamlit as st

from services.pdf_service import procitaj_pdf
from crew_setup import pokreni_crew

st.set_page_config(
    page_title="Study Assistant",
    page_icon="📚"
)

st.title("📚 Multi-Agent Study Assistant")

pdf = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

days = st.number_input(
    "Days until exam",
    min_value=1,
    max_value=60,
    value=7
)

if st.button("Generate"):

    if pdf is None:
        st.warning("Upload a PDF.")
    else:

        text = procitaj_pdf(pdf)

        with st.spinner(
            "Agents are working..."
        ):

            rezultat = pokreni_crew(
                text,
                days
            )

        st.write(rezultat)