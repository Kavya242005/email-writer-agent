"""
Email Writer Agent
------------------
Agent pattern: Draft -> Self-critique -> Revise (the "reflection" pattern).
The LLM writes a draft, reviews its own draft against a checklist,
then rewrites it using that feedback.

Run:  streamlit run app.py
"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).parent / ".env", override=True)
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# Shared rule for every step, so no step invents details.
NO_INVENTION_RULE = (
    "STRICT RULE: Use ONLY the facts given in the brief. "
    "Never invent names, dates, times, phone numbers, emails, places, "
    "numbers or any other details. If the email needs a detail that is not "
    "in the brief, write a placeholder in square brackets, e.g. "
    "[Warden's name], [Start date], [Return date], [Phone number]. "
    "If the recipient's name is not given, greet them by their role "
    "(e.g. 'Dear Sir/Madam' or 'Dear Warden')."
)


@st.cache_resource
def get_client():
    key = os.getenv("GROQ_API_KEY")
    if not key or key.startswith("your_") or key.startswith("gsk_your"):
        st.error("GROQ_API_KEY missing. Put your real key in the .env file.")
        st.stop()
    return Groq(api_key=key)


def ask(system: str, user: str, temperature: float = 0.7) -> str:
    resp = get_client().chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return resp.choices[0].message.content.strip()


# ---------- Agent steps ----------
def draft_email(brief: str) -> str:
    system = (
        "You are an expert professional email writer. "
        "Write a complete email with a 'Subject:' line first, then the body. "
        "Be clear, specific and natural. " + NO_INVENTION_RULE
    )
    return ask(system, brief, temperature=0.5)


def critique_email(brief: str, draft: str) -> str:
    system = (
        "You are a strict email reviewer. Review the draft against the brief. "
        "Check: 1) clear purpose in first 2 lines, 2) correct tone, 3) right length, "
        "4) all key points covered, 5) clear call-to-action, 6) grammar, "
        "7) MOST IMPORTANT: any name, date, number or detail that is NOT in the "
        "brief must be removed or replaced with a [placeholder]. "
        "Never suggest adding specific details that are not in the brief; "
        "suggest a [placeholder] instead. "
        "Return a short numbered list of concrete fixes."
    )
    return ask(system, f"BRIEF:\n{brief}\n\nDRAFT:\n{draft}", temperature=0.2)


def revise_email(brief: str, draft: str, feedback: str) -> str:
    system = (
        "Rewrite the email applying the fixes from the feedback. "
        + NO_INVENTION_RULE
        + " If any feedback asks for a detail that is not in the brief, use a "
        "[placeholder] instead of making it up. "
        "Return only the final email (Subject line + body), nothing else."
    )
    return ask(system, f"BRIEF:\n{brief}\n\nDRAFT:\n{draft}\n\nFEEDBACK:\n{feedback}", 0.3)


# ---------- UI ----------
st.set_page_config(page_title="Email Writer Agent", page_icon="✉️")
st.title("✉️ Email Writer Agent")
st.caption("Draft → self-critique → revise")

purpose = st.text_input("What is the email for?", "Follow up on my internship application")
recipient = st.text_input("Recipient (name / role)", "HR Manager")
sender = st.text_input("Your name", "Kavyasri")
points = st.text_area(
    "Key points to include",
    "Applied last week for AI intern role\nMTech student\nCan share resume and projects",
)
extra = st.text_area(
    "Extra details (optional): dates, phone, place, etc.",
    placeholder="e.g. Leaving 20 Dec, returning 22 Dec. Phone: ...",
)
col1, col2 = st.columns(2)
tone = col1.selectbox("Tone", ["Formal", "Friendly-professional", "Persuasive", "Apologetic", "Concise"])
length = col2.selectbox("Length", ["Short (≤100 words)", "Medium (100-200 words)", "Long (200+ words)"])

if st.button("Generate email", type="primary"):
    brief = (
        f"Purpose: {purpose}\nRecipient: {recipient}\nSender: {sender}\n"
        f"Tone: {tone}\nLength: {length}\nKey points:\n{points}\n"
        f"Extra details: {extra.strip() or 'None given'}"
    )
    with st.status("Agent working...", expanded=True) as status:
        st.write("📝 Writing first draft...")
        draft = draft_email(brief)
        st.write("🔍 Reviewing the draft...")
        feedback = critique_email(brief, draft)
        st.write("✨ Revising...")
        final = revise_email(brief, draft, feedback)
        status.update(label="Done!", state="complete")

    st.subheader("Final email")
    if "[" in final:
        st.info("Fill in the [placeholders] before sending.")
    st.text_area("Copy it from here", final, height=300)
    st.download_button("Download .txt", final, file_name="email.txt")

    with st.expander("See first draft"):
        st.write(draft)
    with st.expander("See agent's self-critique"):
        st.write(feedback)
