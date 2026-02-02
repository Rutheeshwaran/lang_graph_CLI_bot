from datetime import datetime, timedelta
import requests
from langgraph.graph import StateGraph, END
from typing import TypedDict
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv
load_dotenv()

# =========================
# 🔑 ADD YOUR GNEWS API KEY
# =========================

API_KEY = os.getenv("GNEWS_API_KEY")


# =========================
# 🤖 LLM (Ollama Llama 3.1)
# =========================
llm = Ollama(model="llama3.1:latest")

# =========================
# 🧠 State Definition
# =========================
class NewsState(TypedDict):
    category: str
    keyword: str
    articles: list
    summary: str


# =========================
# 📰 Node 1: Fetch News (with fallback)
# =========================
def fetch_news_node(state: NewsState):

    keyword = state["keyword"]
    category = state["category"]

    def call_search(from_time=None, use_category=True):
        url = "https://gnews.io/api/v4/search?"
        params = []

        if keyword:
            params.append(f"q={keyword}")

        if use_category:
            params.append(f"category={category}")

        if from_time:
            params.append(f"from={from_time}")

        params.append("sortby=publishedAt")
        params.append(f"apikey={API_KEY}")

        final_url = url + "&".join(params)
        return requests.get(final_url).json()

    # 1️⃣ Last 10 minutes
    ten_min = (datetime.utcnow() - timedelta(minutes=10)).isoformat() + "Z"
    data = call_search(from_time=ten_min)

    if data.get("articles"):
        print("✅ Found news in last 10 minutes")
        state["articles"] = data["articles"]
        return state

    print("⚠ No news in last 10 mins → Trying 1 hour")

    # 2️⃣ Last 1 hour
    one_hour = (datetime.utcnow() - timedelta(hours=1)).isoformat() + "Z"
    data = call_search(from_time=one_hour)

    if data.get("articles"):
        print("✅ Found news in last 1 hour")
        state["articles"] = data["articles"]
        return state

    print("⚠ No news in 1 hour → Removing category")

    # 3️⃣ Remove category
    data = call_search(use_category=False)

    if data.get("articles"):
        print("✅ Found news by keyword only")
        state["articles"] = data["articles"]
        return state

    print("⚠ No keyword news → Fetching top headlines")

    # 4️⃣ Top headlines fallback
    url = f"https://gnews.io/api/v4/top-headlines?apikey={API_KEY}"
    data = requests.get(url).json()

    state["articles"] = data.get("articles", [])
    return state


# =========================
# 🤖 Node 2: LLM Summarization
# =========================
def summarize_node(state: NewsState):

    articles = state.get("articles", [])

    if not articles:
        state["summary"] = "No news available."
        return state

    content = "\n\n".join(
        [
            f"Title: {a.get('title','')}\nDescription: {a.get('description','')}"
            for a in articles[:5]
        ]
    )

    prompt = f"""
    You are a professional news analyst.

    Summarize the following latest news clearly.
    Then provide:
    1. Overall sentiment (Positive/Negative/Neutral)
    2. Key trend insight in 2-3 lines.

    News:
    {content}
    """

    response = llm.invoke(prompt)

    state["summary"] = response
    return state


# =========================
# 🔗 Build LangGraph
# =========================
builder = StateGraph(NewsState)

builder.add_node("fetch_news", fetch_news_node)
builder.add_node("summarize", summarize_node)

builder.set_entry_point("fetch_news")
builder.add_edge("fetch_news", "summarize")
builder.add_edge("summarize", END)

graph = builder.compile()


# =========================
# 📊 Save Mermaid Diagram
# =========================
def save_mermaid_diagram():

    mermaid_code = graph.get_graph().draw_mermaid()

    os.makedirs("flowcharts", exist_ok=True)

    mmd_path = "flowcharts/news_graph.mmd"
    png_path = "flowcharts/news_graph.png"

    # Save .mmd file
    with open(mmd_path, "w") as f:
        f.write(mermaid_code)

    # Generate PNG diagram (requires mermaid CLI)
    os.system(f"mmdc -i {mmd_path} -o {png_path}")

    print(f"\n📊 Flowchart saved:")
    print(f" - {mmd_path}")
    print(f" - {png_path}")


# =========================
# 🚀 MAIN
# =========================
if __name__ == "__main__":

    print("\n==== Live AI News Analyzer ====\n")

    category = input("Enter category (general/business/technology/sports/health): ")
    keyword = input("Enter keyword: ")

    save_mermaid_diagram()

    result = graph.invoke({
        "category": category,
        "keyword": keyword,
        "articles": [],
        "summary": ""
    })

    print("\n===== AI SUMMARY =====\n")
    print(result["summary"])
