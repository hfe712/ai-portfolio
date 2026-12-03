import streamlit as st

from style import setup_page


def home():
    setup_page("AI Portfolio")
    st.title("AI Integration Portfolio")
    st.subheader("Hi, I'm Hunter Evans")

    st.write(
        "I'm a full stack software engineer who builds practical applications with large "
        "language models. Each page on this site is a **working demo** of a different kind of "
        "AI integration, using a different provider, with notes on how it works."
    )

    st.header("Projects", divider="blue")

    st.markdown("#### AI Chatbot")
    st.markdown("**Claude (Anthropic)** · Streaming chat with conversation memory and usage limits.")
    st.page_link("pages/1_Claude_Chatbot.py", label="Open the chatbot")

    st.markdown("#### Ask About Hunter")
    st.markdown(
        "**Gemini (Google)** · Function calling: the model decides which Python functions to run "
        "to look up facts about my experience, and shows you every call it makes."
    )
    st.page_link("pages/2_Gemini_Chatbot.py", label="Open the function-calling demo")

    st.markdown("#### Document Q&A")
    st.markdown(
        "**OpenAI** · Retrieval-augmented generation (RAG) built from scratch: semantic search "
        "over documents about me, with cited sources and similarity scores."
    )
    st.page_link("pages/3_Openai_Chatbot.py", label="Open the RAG demo")

    st.header("About this site", divider="blue")
    st.write(
        "Built with Python and Streamlit. "
        "Source code is on [GitHub](https://github.com/YOUR-USERNAME/ai-portfolio)."
    )


pages = {
    "": [st.Page(home, title="Home", default=True)],
    "Chatbots": [
        st.Page("pages/1_Claude_Chatbot.py", title="Claude Chatbot"),
        st.Page("pages/2_Gemini_Chatbot.py", title="Gemini Chatbot"),
        st.Page("pages/3_Openai_Chatbot.py", title="OpenAI Chatbot"),
    ],
}

st.navigation(pages).run()