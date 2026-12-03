import streamlit as st

st.set_page_config(page_title="AI Portfolio", page_icon="🤖", layout="wide")

st.title("AI Integration Portfolio")
st.subheader("Hi, I'm Hunter 👋")

st.write(
    "I build practical applications with large language models. "
    "This site is a collection of working demos. Each page shows a "
    "different kind of AI integration, with notes on how it works."
)

st.divider()

st.header("Projects")
st.info("Claude Chatbot: A simple chatbot tasked to assist on this portfolio page.")
st.info("Gemini Chatbot: A chatbot that uses function based information retrieval.")
st.divider()

st.header("About this site")
st.write(
    "Built with Python and Streamlit. "
    "Source code is on [GitHub](https://github.com/hfe712/ai-portfolio)."
)