import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI Content Generator", page_icon="✍️")
PERSONAS = {
    "Writer": "You are a professional copywriter.",
    "Coder": "You are an expert software engineer."
}
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": PERSONAS["Writer"]}]
persona = st.sidebar.selectbox("Choose a persona", options=list(PERSONAS.keys()))
base_system = PERSONAS[persona]
system_prompt = base_system
# ── Setup ─────────────────────────────────────────────
st.set_page_config(page_title="AI Content Generator", page_icon="✍️")
client = Groq()
if st.session_state.messages and st.session_state.messages[0]["content"] != system_prompt:
    st.session_state.messages[0]["content"] = system_prompt
# ── Page title ────────────────────────────────────────
st.title("✍️ AI Content Generator")
st.write("Fill in the details below and click Generate.")

# ── Inputs ────────────────────────────────────────────
product  = st.text_input("Product or service name", placeholder="e.g. Protein shake")
audience = st.text_input("Target audience",          placeholder="e.g. gym beginners 20-30")
platform = st.selectbox("Platform", ["Instagram", "LinkedIn", "Facebook", "Google"])
tone     = st.selectbox("Tone",     ["Motivational", "Professional", "Funny", "Sophisticated"])
uploaded = st.sidebar.file_uploader("Upload a .txt file", type=["txt"])
# ── Generate button ───────────────────────────────────
if st.button("✨ Generate Ad", use_container_width=True):
    if not product or not audience:
        st.warning("Please fill in both product and audience fields.")
    else:
        with st.spinner("Generating your ad..."):
            # 1. Prepare the prompt (keep your existing prompt logic here)
            prompt = f"""Write a {platform} ad for: Product: {product} Audience: {audience} Tone: {tone}..."""
            
            # 2. Capture uploaded file text
            file_text = uploaded.getvalue().decode("utf-8") if uploaded else "No extra background info."
            
            # 3. Build the system prompt
            combined_system_prompt = f"You are an expert marketer. Here is background info about the user: {file_text}"
            
            # 4. API Call (Single, clean version)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": combined_system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            
            # 5. Save and display
            result = response.choices[0].message.content
            st.session_state["ad_result"] = result
            st.write(result)
# ── Show result if it exists ──────────────────────────
if "ad_result" in st.session_state:
    st.divider()
    st.subheader("Your generated ad")
    st.write(st.session_state["ad_result"])
    st.download_button(
        label="📥 Download ad",
        data=st.session_state["ad_result"],
        file_name="generated_ad.txt"
    )
st.sidebar.divider()
st.sidebar.subheader("📎 Upload a document")

# Build system prompt — with or without file
base_system = PERSONAS[persona]

if uploaded:
    file_text = uploaded.read().decode("utf-8")
    system_prompt = f"""{base_system}

The user has uploaded a document. Use it to answer their questions:
--- DOCUMENT START ---
{file_text[:3000]}
--- DOCUMENT END ---"""
    st.sidebar.success(f"✅ {uploaded.name} loaded")
else:
    system_prompt = base_system

# Update the system message if it changed
if st.session_state.messages[0]["content"] != system_prompt:
    st.session_state.messages[0]["content"] = system_prompt
