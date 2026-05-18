import re
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def scrape_url(url: str) -> tuple:
    """Scrape clean text content from a URL."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted tags
        for tag in soup(["script", "style", "nav", "footer", "header",
                         "aside", "form", "iframe", "noscript", "ads"]):
            tag.decompose()

        # Get title
        title = soup.title.string.strip() if soup.title else "Untitled"

        # Extract main content — prefer article/main tags
        main = soup.find("article") or soup.find("main") or soup.find("div", class_=re.compile(r"content|article|post|body", re.I))
        text_source = main if main else soup

        # Get paragraphs
        paragraphs = text_source.find_all(["p", "h1", "h2", "h3", "h4", "li"])
        text = "\n".join(p.get_text(separator=" ", strip=True) for p in paragraphs if p.get_text(strip=True))

        # Clean whitespace
        text = re.sub(r"\n{3,}", "\n\n", text).strip()

        word_count = len(text.split())

        if word_count < 50:
            return None, title, 0, "Page has too little readable content. Try a different URL."

        return text, title, word_count, None

    except requests.exceptions.Timeout:
        return None, "", 0, "Request timed out. The website took too long to respond."
    except requests.exceptions.HTTPError as e:
        return None, "", 0, f"HTTP error: {e.response.status_code}"
    except Exception as e:
        return None, "", 0, str(e)


def summarize_content(content: str, title: str, style: str, language: str) -> tuple:
    """Summarize scraped content using GPT-4."""

    # Truncate to avoid token limits
    if len(content) > 10000:
        content = content[:10000] + "\n\n[Content truncated...]"

    style_map = {
        "Concise (5 bullets)": "Write exactly 5 bullet points covering the most important points.",
        "Detailed (paragraph)": "Write 3-4 detailed paragraphs covering all key aspects.",
        "Key Facts & Numbers": "Extract and list all important facts, statistics, and numbers mentioned.",
        "ELI5 (Simple English)": "Explain this like I'm 5 years old using very simple language and analogies.",
        "Executive Briefing": "Write a professional executive briefing with: Overview, Key Findings, and Implications.",
    }

    lang_instruction = f"Write your response in {language}." if language != "English" else ""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"""You are an expert content analyst and summarizer.
{style_map.get(style, style_map['Concise (5 bullets)'])}
{lang_instruction}

After the summary, add these two lines:
KEY_POINTS: point1 | point2 | point3 | point4 | point5
SENTIMENT: Positive | Negative | Neutral | Mixed"""},
            {"role": "user", "content": f"Title: {title}\n\nContent:\n{content}"}
        ],
        temperature=0.3,
        max_tokens=1200
    )

    raw = response.choices[0].message.content.strip()

    # Parse key points
    key_points = []
    sentiment = "Neutral"

    if "KEY_POINTS:" in raw:
        parts = raw.split("KEY_POINTS:")
        summary = parts[0].strip()
        rest = parts[1].strip()

        if "SENTIMENT:" in rest:
            kp_part, sent_part = rest.split("SENTIMENT:")
            key_points = [p.strip() for p in kp_part.split("|") if p.strip()]
            sentiment = sent_part.strip().split("\n")[0].strip()
        else:
            key_points = [p.strip() for p in rest.split("|") if p.strip()]
    else:
        summary = raw

    return summary, key_points, sentiment
