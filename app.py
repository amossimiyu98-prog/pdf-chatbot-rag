
import os
import streamlit as st

from rag import (
    load_pdf,
    split_documents,
    create_vectorstore,
    save_vectorstore,
    ask_question
)

st.set_page_config(
    page_title="PDF Chatbot",
    page_icon="📄"
)

st.title("📄 Interactive PDF Chatbot")

with st.sidebar:

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    process = st.button("Process PDF")

if process and uploaded_file:

    os.makedirs("uploads", exist_ok=True)

    pdf_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.read())

    documents = load_pdf(pdf_path)

    chunks = split_documents(documents)

    vectorstore = create_vectorstore(chunks)

    save_vectorstore(vectorstore)

    st.success("PDF processed successfully!")

    st.write(f"Pages: {len(documents)}")

    st.write(f"Chunks: {len(chunks)}")

    st.success("Vector database created!")

    st.divider()

if os.path.exists("vectorstore"):

    st.divider()
    st.header("💬 Ask Questions")

    question = st.text_input("Enter your question")

    if st.button("Ask"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:

            with st.spinner("Thinking..."):
                response = ask_question(question)

            st.success("Answer")
            st.write(response["answer"])

            st.divider()
            st.subheader("📚 Sources")

            for i, doc in enumerate(response["sources"], start=1):

                page = doc.metadata.get("page", "Unknown")

                if isinstance(page, int):
                    page += 1

                st.markdown(f"### Source {i} (Page {page})")
                st.info(doc.page_content[:500] + "...")