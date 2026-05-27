
import streamlit as st
from groq import Groq

# ── Setup ─────────────────────────────────────────────
st.set_page_config(page_title="AI Content Generator", page_icon="✍️")
client = Groq()

# ── Page title ────────────────────────────────────────
st.title("✍️ AI Content Generator")
st.write("Fill in the details below and click Generate.")

# ── Inputs ────────────────────────────────────────────
product  = st.text_input("Product or service name", placeholder="e.g. Protein shake")
audience = st.text_input("Target audience",          placeholder="e.g. gym beginners 20-30")
platform = st.selectbox("Platform", ["Instagram", "LinkedIn", "Facebook", "Google"])
tone     = st.selectbox("Tone",     ["Motivational", "Professional", "Funny", "Sophisticated"])

# ── Generate button ───────────────────────────────────
if st.button("✨ Generate Ad", use_container_width=True):
    if not product or not audience:
        st.warning("Please fill in both product and audience fields.")
    else:
        with st.spinner("Generating your ad..."):
            prompt = f"""Write a {platform} ad for:
Product: {product}
Audience: {audience}
Tone: {tone}

Format:
Headline: (max 8 words)
Body: (2 sentences)
Call to action: (one line)
Hashtags: (5 tags)"""

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role":"system", "content":"You are an expert marketing copywriter."},
                    {"role":"user",   "content": prompt}
                ]
            )
            result = response.choices[0].message.content
            st.session_state["ad_result"] = result  # save it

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