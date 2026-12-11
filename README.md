# ✉️ Email Writer Agent

An LLM agent that writes professional emails using the **reflection pattern**: it drafts, critiques its own draft, then revises it.

![screenshot](screenshot.png)

## How it works

1. **Draft:** the LLM writes a first version from your brief (purpose, recipient, key points, tone, length).
2. **Critique:** the LLM reviews its own draft against a checklist: clear purpose, right tone and length, all points covered, call-to-action, grammar, no invented facts.
3. **Revise:** the LLM rewrites the email applying every fix.

The app shows the final email plus the first draft and the critique, so you can see the agent's reasoning.

## Setup

Requires Python 3.10+.

```bash
git clone https://github.com/<your-username>/email-writer-agent.git
cd email-writer-agent

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
```

Get a free API key at [console.groq.com/keys](https://console.groq.com/keys), then:

```bash
copy .env.example .env         # Windows
# cp .env.example .env         # Mac/Linux
```

Open `.env` and set `GROQ_API_KEY=gsk_...`.

## Run

```bash
streamlit run app.py
```

Opens at http://localhost:8501.

## Deploy free on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and connect this repo.
2. Main file: `app.py`.
3. In **Advanced settings → Secrets** add:
   ```
   GROQ_API_KEY = "gsk_..."
   ```
4. Deploy and add the live link to the top of this README.

## Tech stack

Python · Streamlit · Groq API (Llama 3.3 70B)

## Ideas to extend

- "Reply mode": paste an incoming email and generate a reply
- Save drafts history
- Send directly via Gmail API
