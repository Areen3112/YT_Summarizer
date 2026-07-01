import validators
import streamlit as st

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import (
    YoutubeLoader,
    UnstructuredURLLoader,
)

# -----------------------------
# Streamlit Configuration
# -----------------------------
st.set_page_config(
    page_title="YouTube Summarizer",
    page_icon="🤖"
)

st.title("🤖 YouTube & Website Summarizer")
st.subheader("Summarize YouTube videos and webpages in seconds!")

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    groq_api_key = st.text_input(
        "Enter your Groq API Key",
        type="password"
    )

generic_url = st.text_input(
    "Enter YouTube or Website URL",
    placeholder="https://..."
)

# -----------------------------
# LLM
# -----------------------------
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model="llama-3.3-70b-versatile"
)

# -----------------------------
# Prompt
# -----------------------------
prompt = PromptTemplate(
    template="""
Provide a detailed summary of the following content in around 300 words.

{text}
""",
    input_variables=["text"],
)

# -----------------------------
# Button
# -----------------------------
if st.button("Summarize"):

    if not groq_api_key.strip():
        st.error("Please enter your Groq API Key.")

    elif not generic_url.strip():
        st.error("Please enter a URL.")

    elif not validators.url(generic_url):
        st.error("Please enter a valid URL.")

    else:

        try:

            with st.spinner("Loading document..."):

                # -----------------------------
                # Load documents
                # -----------------------------
                if (
                    "youtube.com" in generic_url
                    or "youtu.be" in generic_url
                ):
                    loader = YoutubeLoader.from_youtube_url(
                        generic_url,
                        add_video_info=False,
                    )

                else:
                    loader = UnstructuredURLLoader(
                        urls=[generic_url],
                        ssl_verify=False,
                        headers={
                            "User-Agent": (
                                "Mozilla/5.0 "
                                "(Windows NT 10.0; Win64; x64) "
                                "AppleWebKit/537.36 "
                                "(KHTML, like Gecko) "
                                "Chrome/124.0 Safari/537.36"
                            )
                        },
                    )

                docs = loader.load()

                if len(docs) == 0:
                    st.error("No content found.")
                    st.stop()

                # -----------------------------
                # Summarization Chain
                # -----------------------------
                chain = load_summarize_chain(
                    llm=llm,
                    chain_type="stuff",
                    prompt=prompt,
                )

                # -----------------------------
                # Generate Summary
                # -----------------------------
                result = chain.invoke(
                    {
                        "input_documents": docs
                    }
                )

                st.success("Summary Generated!")

                st.write(result["output_text"])

        except Exception as e:
            st.exception(e)