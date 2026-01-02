# 🤖 AI Code Reviewer (Multi-Agent System)

A **production-ready, modular AI Code Reviewer** built using **LangChain**, **LangGraph**, and **Groq LLMs**.
The system simulates a **real software engineering team** by using **multiple specialized AI agents** to review code for bugs, security issues, performance bottlenecks, and code quality.

---

## 🚀 Why This Project?

Code reviews are critical but time-consuming. This project demonstrates how **Generative AI + Multi-Agent Architecture** can automate first-level code reviews while maintaining engineering best practices.

This is **not a single-file demo** — it follows **clean architecture**, separation of concerns, and scalable design.

---

## 🧠 Key Features

* 🐞 **Bug Detection Agent** – Finds logical and runtime issues
* 🔐 **Security Review Agent** – Detects vulnerabilities & insecure patterns
* ⚡ **Performance Agent** – Identifies inefficiencies & scalability issues
* 🎨 **Style Agent** – Reviews readability & PEP8 compliance
* 🔗 **LangGraph Orchestration** – Coordinates agents via shared state
* 🧱 **Modular Design** – Each agent is independent and reusable
* 🖥️ **Streamlit UI** – Simple interface for real-time reviews

---

## 🏗️ Architecture Overview

```
User (Streamlit UI)
        ↓
LangGraph Workflow (Orchestrator)
        ↓
 ┌──────────┬───────────┬────────────┬──────────┐
 │ Bug Agent│ Security  │ Performance│ Style    │
 │          │ Agent     │ Agent      │ Agent    │
 └──────────┴───────────┴────────────┴──────────┘
        ↓
 Structured Review Output
```

Each agent focuses on **one responsibility**, following the **Single Responsibility Principle**.

---

## 📁 Project Structure

```
ai-code-reviewer/
│
├── app.py                  # Streamlit UI (presentation layer)
│
├── config/
│   └── llm.py              # LLM configuration (Groq)
│
├── agents/
│   ├── bug_agent.py        # Bug detection agent
│   ├── security_agent.py   # Security analysis agent
│   ├── performance_agent.py# Performance optimization agent
│   └── style_agent.py      # Code style & readability agent
│
├── graph/
│   └── workflow.py         # LangGraph orchestration
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **LangChain (Runnable API)**
* **LangGraph** (multi-agent orchestration)
* **Groq LLMs** (`llama-3.1-70b-versatile`)
* **Streamlit** (UI)
* **dotenv** (secure configuration)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-code-reviewer.git
cd ai-code-reviewer
```

### 2️⃣ Create Virtual Environment

```bash
conda create -n code_reviewer python=3.10 -y
conda activate code_reviewer
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never commit `.env` files to GitHub.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Paste Python code into the UI and receive a **multi-dimensional AI review**.

---

## 🧪 Example Input

```python
def login(user, password):
    if user == "admin" and password == "1234":
        return True
    return False
```

### Example Output

* ❌ Hardcoded credentials
* 🔐 Security vulnerability
* ⚡ Poor scalability
* 🎨 Missing documentation

---

## 🧠 Engineering Highlights (Interview-Ready)

* Designed a **multi-agent AI system** using LangGraph
* Used **Runnable-based LangChain API** (no deprecated APIs)
* Followed **clean architecture & separation of concerns**
* Built agents as **independent, testable modules**
* Handled **real-world LLM model deprecations** via config isolation

---

## 🚀 Future Enhancements

* ✅ Final summary & scoring agent
* 🔄 Parallel agent execution
* 📊 JSON / API-ready output
* 🔗 GitHub Pull Request reviewer
* 🧪 Unit test generation agent

---

## 👤 Author

**Kishore Kannan**
AI / ML Engineer | GenAI Developer

* 🔗 GitHub: [https://github.com/Kishorekannann82](https://github.com/Kishorekannann82)
* 🎥 YouTube: Kishorelytics
* 🌐 Portfolio: kishorelytics.netlify.app

---

⭐ If you like this project, give it a star and feel free to fork!
