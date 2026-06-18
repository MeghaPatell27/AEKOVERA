from news_fetcher import get_latest_news
from content_generator import create_caption
from image_generator import generate_post
from google_sheets import save_post

news = get_latest_news()

news_content = f"""
Title:
{news['title']}

Summary:
{news['summary']}
"""

caption = create_caption(news_content)
print("\nGENERATED CONTENT:\n")
print(caption)
print("\n")
image_path = generate_post(news["title"])
print(caption)
save_post(
    news["title"],
    caption,
    image_path
)

print("Saved to Google Sheet Successfully!")