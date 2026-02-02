# 📰 AI News Analyzer (CLI-Based)

A command-line AI-powered news analyzer built using LangGraph, Ollama (Llama 3.1), GNews API, and Mermaid flowchart generation.

This tool fetches the latest news based on category and keyword, applies intelligent fallback logic, and summarizes results using a local LLM.

---

## 🚀 Features

- Fetches news from the last 10 minutes
- Automatic fallback logic:
  1. Last 10 minutes
  2. Last 1 hour
  3. Remove category filter
  4. Top headlines
- Summarizes top 5 articles using Llama 3.1 (local via Ollama)
- Generates and stores Mermaid flowchart diagram
- Fully CLI-based (no web server required)

---

## 📁 Project Structure

```
news_lang_graph/
│
├── news.py
├── requirements.txt
├── .gitignore
├── flowcharts/
│   ├── news_graph.mmd
│   └── news_graph.png
└── venv/
```

---

## 🛠 Requirements

### 1️⃣ Python 3.10+

Check version:

```bash
python --version
```

---

### 2️⃣ Create Virtual Environment

```bash
py -3.10 -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If requirements.txt is not present:

```bash
pip install langgraph langchain-community requests
```

---

### 4️⃣ Install Ollama

Download from:

https://ollama.com

Pull the model:

```bash
ollama pull llama3.1
```

Start Ollama:

```bash
ollama serve
```

---

### 5️⃣ Install Mermaid CLI (for PNG flowchart)

Install Node.js first.

Then:

```bash
npm install -g @mermaid-js/mermaid-cli
```

Verify installation:

```bash
mmdc -v
```

---

## 🔐 API Key Setup

Get your API key from:

https://gnews.io

Inside `news.py`, set:

```python
API_KEY = "YOUR_GNEWS_API_KEY"
```

⚠️ Never push your real API key to GitHub.

---

## ▶️ How To Run

```bash
python news.py
```

You will be prompted:

```
Enter category (general/business/technology/sports/health):
Enter keyword:
```

Example:

```
Category: technology
Keyword: AI
```

---

## 📊 What Happens Internally

1. Fetch news from last 10 minutes  
2. If empty → try last 1 hour  
3. If empty → remove category filter  
4. If empty → fetch top headlines  
5. Summarize top 5 articles using Llama 3.1  
6. Save Mermaid flowchart diagram  

---

## 📂 Output

CLI Output:
- AI-generated summary
- Overall sentiment
- Key trend insight

Generated Files:

```
flowcharts/news_graph.mmd
flowcharts/news_graph.png
```

---

## 🧠 Technologies Used

- LangGraph (workflow orchestration)
- Ollama (local LLM runtime)
- Llama 3.1
- GNews API
- Mermaid CLI

---

## ⚠️ Notes

- Llama 3.1 may take several seconds on CPU.
- Free GNews API may delay very recent articles.
- This project runs fully in CLI (no server or frontend).

---

## 📌 Future Improvements

- Structured sentiment scoring
- Financial impact detection
- Vector database storage
- Auto-refresh mode
- Multi-agent LangGraph pipeline

---

## 📄 License

MIT License
