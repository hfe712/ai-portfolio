import streamlit as st
from google import genai
from google.genai import errors, types

from resume_tools import TOOLS, TOOLS_BY_NAME

st.set_page_config(page_title="Ask About Hunter", page_icon="🔎")

# --- Settings ---
MODEL = "gemini-3.5-flash-lite"
MAX_USER_MESSAGES = 10
MAX_INPUT_CHARS = 500
MAX_TOOL_ROUNDS = 5  # safety stop so the model can't call functions forever

SYSTEM_INSTRUCTION = (
    "You answer questions from recruiters and hiring managers about Hunter Evans, "
    "a software engineer. Always use the provided functions to look up facts about "
    "Hunter; never guess or invent details. If the functions don't have the answer, "
    "say so and suggest contacting Hunter directly. Refer to Hunter in the third "
    "person, keep answers concise, and politely decline questions unrelated to Hunter."
)

CONFIG = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    tools=TOOLS,
    # We run the function-calling loop ourselves so we can show each call
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
)

st.title("🔎 Ask About Hunter")
st.caption(f"Function calling demo · Powered by Google Gemini ({MODEL})")
st.markdown(
    "This assistant doesn't memorize my resume. When you ask a question, Gemini decides "
    "which **Python functions** to call, my code runs them, and Gemini answers from the "
    "results. Open **Functions called** under any answer to see what happened."
)
st.info(
    "Try: *What did Hunter build at CaseSmart?* · "
    "*Does he have telephony experience?* · *How can I contact him?*"
)


@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


def run_tool(call):
    """Run the Python function Gemini asked for and return its result."""
    func = TOOLS_BY_NAME.get(call.name)
    if func is None:
        return {"error": f"Unknown function: {call.name}"}
    try:
        return func(**(call.args or {}))
    except Exception as e:
        return {"error": str(e)}


def ask_gemini(chat, question):
    """Send a question, handle any function calls, and return (answer, calls_log)."""
    calls_log = []
    response = chat.send_message(question)

    for _ in range(MAX_TOOL_ROUNDS):
        if not response.function_calls:
            break  # Gemini has answered in plain text
        result_parts = []
        for call in response.function_calls:
            result = run_tool(call)
            calls_log.append({"name": call.name, "args": dict(call.args or {}), "result": result})
            result_parts.append(
                types.Part(
                    function_response=types.FunctionResponse(
                        id=call.id, name=call.name, response={"result": result}
                    )
                )
            )
        response = chat.send_message(result_parts)  # send results back to Gemini

    answer = response.text or "Sorry, I couldn't put together an answer. Please try rephrasing."
    return answer, calls_log


def show_calls(calls):
    if not calls:
        return
    with st.expander(f"🔧 Functions called ({len(calls)})"):
        for c in calls:
            args = ", ".join(f'{k}="{v}"' for k, v in c["args"].items())
            st.markdown(f"`{c['name']}({args})`")
            st.json(c["result"], expanded=False)


# Separate session keys from the Claude page, since all pages share session_state
if "gemini_chat" not in st.session_state:
    st.session_state.gemini_chat = get_client().chats.create(model=MODEL, config=CONFIG)
    st.session_state.gemini_messages = []

for msg in st.session_state.gemini_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        show_calls(msg.get("calls"))

user_count = sum(1 for m in st.session_state.gemini_messages if m["role"] == "user")

if user_count >= MAX_USER_MESSAGES:
    st.info("You've reached the message limit for this demo. Clear the chat to start over.")
elif question := st.chat_input("Ask about Hunter's experience...", max_chars=MAX_INPUT_CHARS):
    st.session_state.gemini_messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Looking that up..."):
                answer, calls = ask_gemini(st.session_state.gemini_chat, question)
            st.markdown(answer)
            show_calls(calls)
            st.session_state.gemini_messages.append(
                {"role": "assistant", "content": answer, "calls": calls}
            )
        except errors.APIError as e:
            st.session_state.gemini_messages.pop()
            st.error(f"Something went wrong talking to Gemini: {e}")

if st.session_state.gemini_messages and st.button("Clear chat"):
    del st.session_state.gemini_chat
    st.session_state.gemini_messages = []
    st.rerun()