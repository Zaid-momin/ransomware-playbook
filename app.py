"""Streamlit user interface. Run with: streamlit run app.py"""
import streamlit as st

from export import to_docx, to_pdf
from rag import build_vector_store, generate_playbook, load_llm, retrieve


# cache_resource keeps the models in memory instead of reloading on every click.
@st.cache_resource
def get_store():
    return build_vector_store()


@st.cache_resource
def get_llm():
    return load_llm()


st.title("Ransomware Incident Response Playbook Generator")
incident = st.text_area(
    "Describe the incident",
    placeholder="Files on a Windows server are encrypted. "
                "The attacker appears to have logged in through RDP.",
)

if st.button("Generate playbook"):
    if not incident.strip():
        st.warning("Please describe the incident first.")
    else:
        with st.spinner("Retrieving notes and writing (can take a few minutes)..."):
            chunks = retrieve(get_store(), incident)
            st.session_state.chunks = chunks
            st.session_state.playbook = generate_playbook(get_llm(), incident, chunks)

# session_state keeps the result visible after a download button reruns the page.
if "playbook" in st.session_state:
    playbook = st.session_state.playbook
    st.markdown(playbook)
    st.caption("AI-generated draft. A responder must check it before use.")
    st.download_button("Download DOCX", to_docx(playbook), "playbook.docx")
    st.download_button("Download PDF", to_pdf(playbook), "playbook.pdf")

    with st.expander("Notes used to write this"):
        for chunk in st.session_state.chunks:
            st.markdown(f"**{chunk.metadata['source']}**")
            st.text(chunk.page_content)
