import streamlit as st
from dotenv import load_dotenv
from scraper import scrape_url, summarize_content

load_dotenv()

st.set_page_config(page_title="Web Scraper + AI Summarizer", page_icon="🌐", layout="wide")
st.title("🌐 Web Scraper + AI Summarizer")
st.caption("Paste any URL — get clean content + AI summary instantly")

with st.sidebar:
    st.header("⚙️ Settings")
    summary_style = st.selectbox("Summary Style", [
        "Concise (5 bullets)",
        "Detailed (paragraph)",
        "Key Facts & Numbers",
        "ELI5 (Simple English)",
        "Executive Briefing",
    ])
    output_language = st.selectbox("Output Language", ["English", "Spanish", "French", "Hindi"])

    st.markdown("---")
    st.markdown("**Works great for:**")
    st.markdown("- 📰 News articles")
    st.markdown("- 📝 Blog posts")
    st.markdown("- 📄 Documentation pages")
    st.markdown("- 🔬 Research articles")

    st.markdown("---")
    st.markdown("**Try these URLs:**")
    examples = [
        "https://en.wikipedia.org/wiki/Retrieval-augmented_generation",
        "https://openai.com/research/gpt-4",
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
    ]
    for url in examples:
        st.code(url, language=None)

url = st.text_input("🔗 Enter a URL to scrape", placeholder="https://example.com/article")

if url and st.button("🚀 Scrape & Summarize", use_container_width=True):
    col1, col2 = st.columns([3, 2])

    with col1:
        with st.spinner("🌐 Scraping website..."):
            content, title, word_count, error = scrape_url(url)

        if error:
            st.error(f"❌ Scraping failed: {error}")
        else:
            st.success(f"✅ Scraped successfully!")
            st.markdown(f"### 📄 {title}")

            with st.spinner("🧠 Summarizing with AI..."):
                summary, key_points, sentiment = summarize_content(
                    content, title, summary_style, output_language
                )

            # Metrics
            m1, m2, m3 = st.columns(3)
            m1.metric("Words Scraped", f"{word_count:,}")
            m2.metric("Sentiment", sentiment)
            m3.metric("Style", summary_style.split("(")[0].strip())

            st.markdown("---")
            st.markdown("### 🧠 AI Summary")
            st.markdown(summary)

            st.download_button(
                "📥 Download Summary",
                f"# {title}\n\nURL: {url}\n\n## Summary\n{summary}\n\n## Key Points\n" + "\n".join(f"- {p}" for p in key_points),
                file_name="summary.md",
                mime="text/markdown"
            )

    with col2:
        st.markdown("### 🔑 Key Points")
        for i, point in enumerate(key_points, 1):
            st.markdown(f"**{i}.** {point}")

        st.markdown("---")
        st.markdown("### 📄 Raw Content Preview")
        st.text_area("", content[:2000] + "..." if len(content) > 2000 else content, height=300)
