import google.generativeai as genai
import os
import re

from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _parse_news_content(news_content: str) -> tuple[str, str, str]:
    lines = [line.strip() for line in news_content.splitlines() if line.strip()]
    headline = "AEKOVERA Update"
    summary = "Latest industry update."
    body_lines = []
    mode = None

    for line in lines:
        if line.lower() == "title:" or line.lower() == "headline:":
            mode = "headline"
            continue
        if line.lower() == "summary:":
            mode = "summary"
            continue
        if line.lower() == "news:":
            mode = "body"
            continue

        if mode == "headline":
            headline = line
            mode = None
            continue
        if mode == "summary":
            if summary == "Latest industry update.":
                summary = line
            else:
                summary += " " + line
            continue
        if mode == "body":
            body_lines.append(line)
            continue
        if line and mode is None and not headline:
            headline = line
        elif line and mode is None and not summary:
            summary = line
        else:
            body_lines.append(line)

    return headline, summary, " ".join(body_lines).strip()


def create_caption(news_content):
    news_content = _strip_html(news_content)

    prompt = f"""
You are a professional content creator.

Read the news and produce only the following structure exactly:

HEADLINE:
Maximum 8 words.

SUMMARY:
Maximum 2 lines.

CAPTION:
Maximum 100 words.
Include 3-5 relevant hashtags on the final line.

News:

{news_content}
"""

    try:
        response = model.generate_content(prompt)
        result = response.text.strip()
        if not result or "HEADLINE:" not in result:
            raise ValueError("Invalid model output")
        return _strip_html(result)
    except Exception:
        print("Warning: content generation failed, using fallback caption.")
        headline, summary, body = _parse_news_content(news_content)
        if not body:
            body = summary

        caption_body = body
        caption_words = caption_body.split()
        if len(caption_words) > 95:
            caption_body = " ".join(caption_words[:95]) + "..."

        hashtags = "#CPG #GrowthStrategy #OperatingModel #EYInsights #ConsumerGoods"
        caption = (
            f"HEADLINE:\n{headline}\n\n"
            f"SUMMARY:\n{summary}\n\n"
            f"CAPTION:\nIn today's fast-evolving consumer landscape, CPG companies are constantly seeking ways to reignite growth and adapt. {caption_body} {hashtags}"
        )
        return _strip_html(caption)