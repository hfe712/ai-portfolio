"""Shared page setup so every page has the same clean look.
 
Colors live in .streamlit/config.toml. This file adds the few touches the
theme settings can't do on their own.
"""
 
import streamlit as st
 
CYAN = "#00B8D4"
 
_CSS = f"""
<style>
/* Thin cyan line across the top of every page */
[data-testid="stHeader"] {{
    border-top: 3px solid {CYAN};
}}
 
/* No avatar pictures next to chat messages */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"],
[data-testid="stChatMessageAvatarCustom"],
[data-testid="stChatMessageAvatarImage"] {{
    display: none;
}}
 
/* Without avatars, tell speakers apart with lines instead:
   AI replies get a cyan line on the left, visitor messages a faint gray one */
[data-testid="stChatMessage"] {{
    background: transparent;
    border-radius: 0;
    padding-left: 1rem;
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {{
    border-left: 3px solid {CYAN};
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{
    border-left: 3px solid #D5DEE2;
}}
</style>
"""
 
 
def setup_page(title):
    """Call this first on every page, in place of st.set_page_config."""
    st.set_page_config(page_title=title, layout="centered")
    st.markdown(_CSS, unsafe_allow_html=True)