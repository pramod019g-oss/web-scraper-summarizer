# 🌐 Web Scraper + AI Summarizer

Paste any URL and get clean scraped content + AI-powered summary in seconds. Supports 5 summary styles and multiple languages.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-Scraping-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red)

## 🚀 Features

- 🌐 Scrapes any public URL (articles, blogs, docs, Wikipedia)
- 🧠 5 summary styles: Concise, Detailed, Key Facts, ELI5, Executive Briefing
- 🌍 Multi-language output (English, Spanish, French, Hindi)
- 🔑 Auto key point extraction
- 😊 Sentiment detection (Positive / Negative / Neutral / Mixed)
- 📥 Download summary as markdown file

## 🧠 What You Learn

| Topic | Concept |
|-------|---------|
| Web Scraping | BeautifulSoup HTML parsing |
| Content Extraction | Removing noise from web pages |
| Summarization | Style-specific GPT-4 prompts |
| Error Handling | Timeouts, HTTP errors, empty pages |

## 💡 How It Works

```
URL Input
    ↓
🌐 requests → fetch HTML
    ↓
🍜 BeautifulSoup → extract clean text
    ↓
🧠 GPT-4o-mini → summary + key points + sentiment
    ↓
📥 Download as markdown
```

## ⚙️ Setup

```bash
git clone https://github.com/pramod019g-oss/web-scraper-summarizer.git
cd web-scraper-summarizer
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
streamlit run app.py
```

## 📁 Project Structure

```
web-scraper-summarizer/
├── app.py        # Streamlit UI
├── scraper.py    # BeautifulSoup scraper + GPT-4 summarizer
├── requirements.txt
├── .env.example
└── README.md
```

## 🗺️ Part of 30 AI Projects Series

**Project 12/30** in the [AI Engineer Projects](https://github.com/pramod019g-oss) series.

| # | Project | Topic |
|---|---------|-------|
| 01 | [Resume Analyzer](https://github.com/pramod019g-oss/resume-analyzer) | Prompt engineering |
| 02 | [YouTube Summarizer](https://github.com/pramod019g-oss/youtube-summarizer) | Summarization |
| 03 | [PDF Chat RAG](https://github.com/pramod019g-oss/pdf-chat-rag) | Basic RAG |
| 04 | [Multi-Doc RAG](https://github.com/pramod019g-oss/multi-doc-rag) | Multi-source RAG |
| 05 | [Hybrid Search](https://github.com/pramod019g-oss/hybrid-search) | BM25 + Vector |
| 06 | [AI Contract Reviewer](https://github.com/pramod019g-oss/ai-contract-reviewer) | Document understanding |
| 07 | [Chatbot with Memory](https://github.com/pramod019g-oss/chatbot-with-memory) | Redis memory |
| 08 | [LangGraph Multi-Agent](https://github.com/pramod019g-oss/langgraph-multi-agent) | Agent orchestration |
| 09 | [Autonomous Research Agent](https://github.com/pramod019g-oss/autonomous-research-agent) | Agent loop |
| 10 | [Text-to-SQL](https://github.com/pramod019g-oss/text-to-sql) | NL → SQL |
| 11 | [Voice Transcriber](https://github.com/pramod019g-oss/voice-transcriber) | Whisper + summarization |
| 12 | Web Scraper + Summarizer ← you are here | Scraping + NLP |
