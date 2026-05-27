import os
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
client = Groq()

# ── Personas — different system prompts ───────────────
PERSONAS = {
    "Helpful Assistant": "You are a helpful, friendly assistant.",
    "Marketing Expert":  "You are an expert digital marketing consultant.",
    "Fitness Coach":     "You are an enthusiastic personal fitness coach.",
    "Career Advisor":    "You are a professional career development advisor.",
}

# ── Sidebar ───────────────────────────────────────────
st.sidebar.title("🤖 AI Chatbot")
persona = st.sidebar.selectbox("Choose a persona", list(PERSONAS.keys()))
st.sidebar.divider()

if st.sidebar.button("🗑️ Clear chat"):
    st.session_state.messages = [{"role":"system","content":PERSONAS[persona]}]
    st.rerun()

msg_count = len([m for m in st.session_state.get("messages",[]) if m["role"]=="user"])
st.sidebar.write(f"Messages sent: {msg_count}")

# ── Initialise messages on first load ─────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [{"role":"system","content":PERSONAS[persona]}]

# ── Page title ────────────────────────────────────────
st.title(f"🤖 {persona}")

# ── Display all messages as chat bubbles ──────────────
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue  # don't show system message
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ── Chat input bar at the bottom ──────────────────────
if prompt := st.chat_input("Type a message..."):

    # Show user bubble immediately
    with st.chat_message("user"):
        st.write(prompt)

    # Add to messages list
    st.session_state.messages.append({"role":"user","content":prompt})

    # Get AI reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=st.session_state.messages
            )
            reply = response.choices[0].message.content
            st.write(reply)

    # Add reply to messages list
    st.session_state.messages.append({"role":"assistant","content":reply})