
# 🧠 Credit Card Benefits Explainer Agent

This project provides a conversational AI assistant that helps users explore and understand **HDFC credit card** benefits. It consists of:

* ⚙️ A **FastAPI backend** that:

  * Fetches credit card details from the HDFC website
  * Uses a language model (GPT-based) to answer user questions contextually

* 🎨 A **Streamlit frontend** that:

  * Lets users choose cards, enter profession & salary
  * Interact with the assistant via sample or custom questions

---

## 🚀 Project Structure

```
credit-card-explainer-agent/
│
├── backend/
│   └── main.py             # FastAPI app with LangGraph workflow
│
├── frontend/
│   └── app.py              # Streamlit UI interface
│
├── assets/
│   └── credit_card_mockup.jpg
│
└── README.md
```

---

## 🖼️ Demo

> 🔗 *Add a screen recording or screenshots here once available.*

---

## 🧩 Features

### 🧠 Backend (FastAPI + LangGraph)

* Fetches live content from HDFC credit card pages
* Processes user questions using GPT-4o (via LangChain & LangGraph)
* Filters answers to only include fact-based information from the website
* Provides professional, non-promotional responses
* Session-tracked using UUIDs

### 🎯 Frontend (Streamlit)

* Allows users to:

  * Choose a card
  * Specify profession and salary
  * Ask credit card–related questions (sample or custom)
* Displays AI-generated responses
* Simple and clean UI

---

## ⚙️ Getting Started

### 📦 1. Clone the repo

```bash
git clone https://github.com/your-username/credit-card-explainer-agent.git
cd credit-card-explainer-agent
```

---

### 🧪 2. Backend Setup (FastAPI)

#### 📁 `backend/main.py`

#### ✅ Requirements

```bash
pip install fastapi langgraph langchain-openai pydantic beautifulsoup4 httpx uvicorn
```

#### 🔑 Set environment variables

```bash
export OPENAI_API_KEY="sk-..."  # Replace with your actual API key
```

#### ▶️ Run backend

```bash
uvicorn backend.main:app --reload
```

> The backend will be available at: `http://localhost:8000/ask`

---

### 🎨 3. Frontend Setup (Streamlit)

#### 📁 `frontend/app.py`

#### ✅ Requirements

```bash
pip install streamlit requests
```

#### 🔑 Set Streamlit secrets (optional)

Create a `.streamlit/secrets.toml`:

```toml
BACKEND_URL = "http://localhost:8000/ask"
```

#### ▶️ Run frontend

```bash
streamlit run frontend/app.py
```

---

## 📬 API Overview

### `POST /ask`

Sends a credit card–related question and returns an AI-generated answer.

#### ✅ Request

```json
{
  "customer_info": {
    "profession": "Engineer",
    "salary": 1000000,
    "card_type": "freedom"
  },
  "user_question": "What are the travel benefits?",
  "url": "https://www.hdfcbank.com/personal/pay/cards/credit-cards/freedom-card-new",
  "session_id": "a1b2c3d4-e5f6-7890-1234-56789abcdef0"
}
```

#### 📤 Response

```json
{
  "answer": "• No specific travel benefits are mentioned...",
  "metadata": {}
}
```

---

## 🛡️ Security Notes

* API key is currently hardcoded — use environment variables or secrets management.
* The app disables SSL verification (`verify=False`) — replace this in production.
* CORS is open to all origins — restrict to trusted domains in deployment.

---

## 🔮 Future Improvements

* Add support for more banks and cards
* Include user login and personalization
* Cache or prefetch card content for performance
* Add PDF export or WhatsApp integration
* Deploy on cloud (Render, GCP, AWS, etc.)

---

## 📄 License

MIT License — free to use and modify for demo purposes.

---

## 🧠 Credits

Created by \[TCS AI Friday Team]
Powered by [LangGraph](https://www.langgraph.dev), [LangChain](https://www.langchain.com/), and [Streamlit](https://streamlit.io/)

