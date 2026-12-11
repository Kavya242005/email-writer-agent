# ✉️ Email Writer Agent

An LLM agent that writes professional emails using the **reflection pattern**: it drafts an email, critiques its own draft, then revises it. It never invents details: anything you didn't provide becomes a `[placeholder]` for you to fill in.

🔗 **Live demo:** _coming soon_

![screenshot](screenshot.png)

## Features

- **3-step agent:** draft → self-critique → revise
- **No hallucinated details:** names, dates and phone numbers are never made up; missing ones appear as `[Warden's name]`, `[Start date]`, etc.
- **Tone and length control:** Formal, Friendly-professional, Persuasive, Apologetic, Concise
- **Optional extra details box** for real dates, phone numbers or places
- **Transparent reasoning:** view the first draft and the agent's critique
- **Download** the final email as a `.txt` file

## How it works

```
Your brief ──► 1. Draft ──► 2. Critique ──► 3. Revise ──► Final email
                              (checks tone, length,
                               clarity, invented facts)
```

1. **Draft:** the LLM writes a first version from your brief (purpose, recipient, key points, extra details, tone, length).
2. **Critique:** the LLM reviews its own draft against a checklist: clear purpose, right tone and length, all points covered, call-to-action, grammar, and **no details that aren't in the brief**.
3. **Revise:** the LLM rewrites the email applying every fix.

### Solving hallucination
In early testing, the revise step invented a warden's name, travel dates and a phone number that were never given. I fixed this by:
- adding a shared **grounding rule** to every step (use only facts from the brief),
- making the critic **flag and remove** invented details instead of asking for more,
- using **[placeholders]** for anything missing, and showing a reminder to fill them in.

## Tech stack

Python · Streamlit · Groq API (`openai/gpt-oss-120b`) · python-dotenv

## Setup

Requires Python 3.10+.

```bash
git clone https://github.com/Kavya242005/email-writer-agent.git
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

Open `.env` and set your key:
```
GROQ_API_KEY=gsk_your_key
GROQ_MODEL=openai/gpt-oss-120b
```

## Run

```bash
streamlit run app.py
```

Opens at http://localhost:8501.

**Windows shortcut:** double-click `run.bat` to start the app without typing commands.

## Deploy free on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and connect this repo.
2. Main file: `app.py`.
3. In **Advanced settings → Secrets** add:
   ```
   GROQ_API_KEY = "gsk_..."
   GROQ_MODEL = "openai/gpt-oss-120b"
   ```
4. Deploy.

## Project structure

```
email-writer-agent/
├── app.py             # Agent logic + Streamlit UI
├── requirements.txt   # Dependencies
├── .env.example       # API key template
├── .gitignore         # Keeps .env and venv out of Git
└── README.md
```

## Ideas to extend

- "Reply mode": paste an incoming email and generate a reply
- Save drafts history
- Send directly via the Gmail API


**Kavyasri**, Integrated MTech, VIT-AP University · [GitHub](https://github.com/Kavya242005)
