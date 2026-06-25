import streamlit as st
from utils.loader import load_pdf

st.title("AI Interview Assistant")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    save_path = f"uploads/{uploaded_file.name}"

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Resume Uploaded")

    docs = load_pdf(save_path)

    st.write("Pages Found:", len(docs))

    st.subheader("Preview")

    st.write(docs[0].page_content[:1000])