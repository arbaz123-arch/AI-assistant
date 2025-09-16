import streamlit as st
import google.generativeai as genai
from deep_translator import GoogleTranslator

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Assistant 🤖", page_icon="🤖", layout="wide")

# Initialize Gemini
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
# model = genai.GenerativeModel("gemini-2.5-flash")
model = genai.GenerativeModel("gemini-1.5-flash")

# ---------------- STATE ----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- FUNCTIONS ----------------
def ask_gemini(prompt, mode):
    """Query Gemini model with different modes."""
    try:
        if mode == "Summarization":
            prompt = f"Summarize this in simple words:\n{prompt}"
        elif mode == "Detailed Answer":
            prompt = f"Explain in detail:\n{prompt}"
        elif mode == "Code Generation":
            prompt = f"Write code for:\n{prompt}"
        elif mode == "Q&A":
            prompt = f"Answer the following question clearly:\n{prompt}"
        # Normal Answer → use as is

        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ Gemini API Error: {str(e)}"


def translate_text(text, target_lang):
    """Translate response into selected language."""
    try:
        if target_lang.lower() == "english":
            return text  # no translation needed
        translated = GoogleTranslator(source="auto", target=target_lang.lower()).translate(text)
        return translated
    except Exception as e:
        return f"⚠️ Translation Error: {str(e)}"


# ---------------- UI ----------------
st.title("🤖 AI Assistant")
st.write("Ask me anything — code, Q&A, text, summarization!")

# Sidebar controls
st.sidebar.title("⚙️ Settings")

mode = st.sidebar.selectbox(
    "Select Mode:",
    ["Normal Answer", "Detailed Answer", "Summarization", "Code Generation", "Q&A"]
)

language = st.sidebar.selectbox(
    "Select Output Language:",
    ["English", "Hindi", "Tamil", "Urdu"]
)

if st.sidebar.button("🗑️ Clear History"):
    st.session_state.chat_history = []

st.sidebar.subheader("📜 Chat History")
for role, message in st.session_state.chat_history:
    st.sidebar.markdown(f"**{role}:** {message}")

# Main input
user_input = st.text_area("💬 Type your query:")

if st.button("Generate"):
    if user_input.strip():
        reply = ask_gemini(user_input, mode)
        reply_translated = translate_text(reply, language)

        # Save chat
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Assistant", reply_translated))

        st.subheader("Assistant's Reply")
        st.markdown(reply_translated)
