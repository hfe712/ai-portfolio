AI Integration Portfolio

Live site: hfe-portfolio.streamlit.app

Three AI chatbots built with Python and Streamlit, each showing a different way to integrate AI:

Claude Chatbot (Anthropic): a streaming chat assistant
Gemini Chatbot (Google): function calling, where the AI calls Python functions to look up facts about my experience
OpenAI Chatbot (OpenAI): retrieval-augmented generation (RAG), where the AI answers from documents and cites its sources

Run it locally
bash
pip install -r requirements.txt
streamlit run Home.py

Add your API keys to .streamlit/secrets.toml first:
ANTHROPIC_API_KEY = "..."
GEMINI_API_KEY = "..."
OPENAI_API_KEY = "..."


About me
I'm Hunter Evans, a full stack software engineer in Huntsville, AL. Contact: hfe712@gmail.com