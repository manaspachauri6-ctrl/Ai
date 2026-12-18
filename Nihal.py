import streamlit as st
from openai import OpenAI

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="PachauriJi AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #FFFFFF;
    margin-top: 20px;
}

.subtitle {
    text-align: center;
    color: #AAAAAA;
    font-size: 16px;
}

.footer {
    text-align: center;
    color: #888888;
    font-size: 13px;
    margin-top: 50px;
}

.stChatMessage {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- API CONNECTION ----------------

client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🤖 PachauriJi AI")

    st.write("Your personal AI assistant")

    st.divider()

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### About")

    st.write(
        "PachauriJi AI is an AI-powered chatbot "
        "that answers your questions using OpenAI."
    )

    st.divider()

    st.caption("Powered by Manas Pachauri")

# ---------------- MAIN TITLE ----------------

st.markdown(
    '<div class="main-title">✳ PachauriJi AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything. Learn anything. Explore AI.</div>',
    unsafe_allow_html=True
)

# ---------------- CHAT HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- WELCOME SCREEN ----------------

if len(st.session_state.messages) == 0:

    st.markdown("### 👋 Welcome to PachauriJi AI!")

    st.write("How can I help you today?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🐍 Explain Python", use_container_width=True):
            st.session_state.pending_prompt = "Explain Python in easy language."

        if st.button("🤖 What is AI?", use_container_width=True):
            st.session_state.pending_prompt = "What is Artificial Intelligence?"

    with col2:
        if st.button("🧠 Explain Machine Learning", use_container_width=True):
            st.session_state.pending_prompt = "Explain Machine Learning."

        if st.button("💻 Learn Web Development", use_container_width=True):
            st.session_state.pending_prompt = "How can I learn web development?"

# ---------------- DISPLAY MESSAGES ----------------

for message in st.session_state.messages:

    avatar = "🧑" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------

user_input = st.chat_input("Message PachauriJi AI...")

# Suggested question handling

if "pending_prompt" in st.session_state:
    user_input = st.session_state.pop("pending_prompt")

# ---------------- GENERATE RESPONSE ----------------

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_input)

    try:

        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner("PachauriJi AI is thinking..."):

                response = client.chat.completions.create(

                    model="gpt-4o-mini",

                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are PachauriJi AI, a helpful AI assistant. "
                                "Answer all questions clearly and in easy language."
                            )
                        }
                    ] + st.session_state.messages
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:

        st.error(f"Something went wrong: {e}")

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    '<div class="footer">✳ PachauriJi AI | Powered by Manas Pachauri</div>',
    unsafe_allow_html=True
)
