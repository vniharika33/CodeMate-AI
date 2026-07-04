import sys
from pathlib import Path

import streamlit as st

# -------------------------------------------------------------------
# Add backend to Python path
# -------------------------------------------------------------------
sys.path.append(
    str(Path(__file__).resolve().parent.parent / "backend")
)

from services.repository_service import RepositoryService
from rag.pipeline import RAGPipeline

# -------------------------------------------------------------------
# Streamlit Page Configuration
# -------------------------------------------------------------------
st.set_page_config(
    page_title="CodeMate-AI",
    page_icon="🤖",
    layout="wide",
)

# -------------------------------------------------------------------
# Cache backend objects
# -------------------------------------------------------------------
@st.cache_resource
def get_repository_service():
    return RepositoryService()


repository_service = get_repository_service()


# -------------------------------------------------------------------
# Header
# -------------------------------------------------------------------
st.title("🤖 CodeMate-AI")
st.caption("AI-powered GitHub Repository Assistant")

st.divider()

# -------------------------------------------------------------------
# Repository Indexing
# -------------------------------------------------------------------
repo_url = st.text_input(
    "GitHub Repository URL",
    placeholder="https://github.com/langchain-ai/langchain"
)

if st.button("📥 Index Repository", use_container_width=True):

    if not repo_url.strip():

        st.warning("Please enter a GitHub repository URL.")

    else:

        with st.spinner("Indexing repository... This may take a minute."):

            try:
                repository_service.index_repository(repo_url)

                st.success("✅ Repository indexed successfully!")

            except Exception as e:

                st.error(f"❌ Error while indexing repository.\n\n{e}")

st.divider()

# -------------------------------------------------------------------
# Chat History
# -------------------------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

question = st.chat_input(
    "Ask anything about the indexed repository..."
)

if question:

    # Show user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                pipeline = RAGPipeline()

                answer = pipeline.ask(question)

                st.markdown(answer)

            except Exception as e:

                answer = f"❌ {e}"

                st.error(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )