# 💬 AI Chatbot MVP

A fast, free AI chatbot built with **Streamlit** and **Groq API**. Built for startup validation — deploy in minutes.

## 🚀 Features
- Multi-turn conversation with memory
- Multiple LLM models (Llama 3.3, Mixtral, Gemma)
- Customizable system prompt
- Temperature control
- Clean, responsive UI

## 🛠️ Tech Stack
- [Streamlit](https://streamlit.io) — frontend UI
- [Groq](https://groq.com) — free, fast LLM API
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variables

## ⚙️ Local Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/yourusername/your-repo.git
   cd your-repo
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add your API key**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=gsk_...
   ```
   Get a free key at → https://console.groq.com/keys

4. **Run the app**
   ```bash
   streamlit run app.py
   ```
   Open `http://localhost:8501` in your browser.

## ☁️ Deploy on Streamlit Cloud

1. Push code to GitHub (never commit `.env`)
2. Go to https://share.streamlit.io
3. Connect your repo → select `app.py`
4. Add `GROQ_API_KEY` under **Advanced settings → Secrets**
5. Click **Deploy**

## 📁 Project Structure
```
├── app.py            # Streamlit UI
├── groq_client.py    # Groq API logic
├── requirements.txt  # Dependencies
├── .env              # Local secrets (not committed)
├── .env.example      # Secret template
└── README.md
```

## 📄 License
MIT


done 