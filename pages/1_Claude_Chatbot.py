import anthropic
import streamlit as st

st.set_page_config(page_title="AI Chatbot", page_icon="💬")

# --- Settings: these keep the public demo cheap and safe ---
MODEL = "claude-haiku-5-5"   # fastest, cheapest Claude model
MAX_TOKENS = 1024            # max length of each reply
MAX_USER_MESSAGES = 10       # messages allowed per chat
MAX_INPUT_CHARS = 2000       # max length of each question

SYSTEM_PROMPT = (
    "You are a friendly, concise assistant on a developer's portfolio site. "
    "Keep answers short and clear unless the user asks for more detail."
)

st.title("💬 AI Chatbot")
st.caption(f"Powered by Claude ({MODEL}) via the Anthropic API")


@st.cache_resource
def get_client():
    return anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])


client = get_client()

# Remember the conversation between reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show the conversation so far
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_count = sum(1 for m in st.session_state.messages if m["role"] == "user")

if user_count >= MAX_USER_MESSAGES:
    st.info("You've reached the message limit for this demo. Clear the chat to start over.")
elif prompt := st.chat_input("Ask me anything...", max_chars=MAX_INPUT_CHARS):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with client.messages.stream(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=SYSTEM_PROMPT,
                messages=st.session_state.messages,
            ) as stream:
                reply = st.write_stream(stream.text_stream)
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except anthropic.APIError as e:
            st.session_state.messages.pop()  # remove the unanswered question
            st.error(f"Something went wrong talking to Claude: {e}")

if st.session_state.messages and st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()