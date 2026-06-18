import os
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Configuration for AEKOVERA branded image generation
LOGO_PATH = "assets/aekovera_logo.png"
OUTPUT_SIZE = (1080, 1080)
BACKGROUND_COLOR = (18, 18, 18)
PANEL_COLOR = (28, 28, 28)
BORDER_COLOR = (255, 255, 255)
TEXT_COLOR = (245, 245, 245)
SECONDARY_TEXT_COLOR = (175, 175, 175)
ACCENT_COLOR = (0, 153, 255)
LOGO_MAX_WIDTH = 260
LOGO_MAX_HEIGHT = 90
LOGO_PADDING = 40
TOP_BAR_HEIGHT = 170
BOTTOM_BAR_HEIGHT = 110
TEXT_MARGIN = 80
HEADLINE_FONT_SIZE = 66
SUBHEAD_FONT_SIZE = 32
SOURCE_FONT_SIZE = 26
LINE_SPACING = 16

# Optional font paths; if you want custom fonts, place them in assets/ and update these values.
HEADLINE_FONT_PATH = "assets/Inter-Bold.ttf"
BODY_FONT_PATH = "assets/Inter-Regular.ttf"
SOURCE_FONT_PATH = "assets/Inter-Regular.ttf"


def _load_font(path, size):
    if path and os.path.exists(path):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass

    fallback_fonts = [
        "arial.ttf",
        "Arial.ttf",
        "DejaVuSans-Bold.ttf",
        "DejaVuSans.ttf",
    ]
    for font_name in fallback_fonts:
        try:
            return ImageFont.truetype(font_name, size)
        except OSError:
            continue

    return ImageFont.load_default()


def _wrap_text(text, font, max_width, draw):
    lines = []
    for paragraph in text.split("\n"):
        paragraph = paragraph.strip()
        if not paragraph:
            lines.append("")
            continue
        words = paragraph.split()
        line = ""
        for word in words:
            test_line = f"{line} {word}".strip()
            text_width = draw.textbbox((0, 0), test_line, font=font)[2]
            if text_width <= max_width:
                line = test_line
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def _draw_logo(draw, image):
    if os.path.exists(LOGO_PATH):
        try:
            logo = Image.open(LOGO_PATH).convert("RGBA")
            logo_ratio = logo.width / logo.height
            logo_width = min(LOGO_MAX_WIDTH, logo.width)
            logo_height = int(logo_width / logo_ratio)
            if logo_height > LOGO_MAX_HEIGHT:
                logo_height = LOGO_MAX_HEIGHT
                logo_width = int(logo_height * logo_ratio)
            logo = logo.resize((logo_width, logo_height), Image.LANCZOS)
            logo_position = (LOGO_PADDING, (TOP_BAR_HEIGHT - logo_height) // 2)
            image.paste(logo, logo_position, logo)
            return logo_position[0] + logo_width + 30
        except Exception:
            pass

    brand_font = _load_font(HEADLINE_FONT_PATH, 42)
    brand_text = "AEKOVERA"
    draw.text((LOGO_PADDING, (TOP_BAR_HEIGHT - 42) // 2), brand_text, fill=TEXT_COLOR, font=brand_font)
    return LOGO_PADDING + draw.textbbox((0, 0), brand_text, font=brand_font)[2] + 30


def _sanitize_filename(text: str) -> str:
    sanitized = "".join(c for c in text if c.isalnum() or c in (" ", "-", "_")).rstrip()
    sanitized = sanitized[:60].strip().replace(" ", "_")
    return sanitized or "aekovera_post"


def generate_post(headline, output_path: str | None = None):
    if output_path is None:
        from datetime import datetime

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_headline = _sanitize_filename(headline)
        output_path = f"output/post_{timestamp}_{safe_headline}.png"

    image = Image.new("RGB", OUTPUT_SIZE, color=BACKGROUND_COLOR)
    draw = ImageDraw.Draw(image)

    draw.rectangle([(0, 0), (OUTPUT_SIZE[0], TOP_BAR_HEIGHT)], fill=PANEL_COLOR)
    draw.rectangle(
        [(0, OUTPUT_SIZE[1] - BOTTOM_BAR_HEIGHT), (OUTPUT_SIZE[0], OUTPUT_SIZE[1])],
        fill=PANEL_COLOR,
    )

    accent_bar_x = LOGO_PADDING
    accent_bar_y = TOP_BAR_HEIGHT + 40
    accent_bar_width = 12
    accent_bar_height = 100
    draw.rectangle(
        [
            (accent_bar_x, accent_bar_y),
            (accent_bar_x + accent_bar_width, accent_bar_y + accent_bar_height),
        ],
        fill=ACCENT_COLOR,
    )

    brand_end_x = _draw_logo(draw, image)

    headline_font = _load_font(HEADLINE_FONT_PATH, HEADLINE_FONT_SIZE)
    body_font = _load_font(BODY_FONT_PATH, SUBHEAD_FONT_SIZE)
    source_font = _load_font(SOURCE_FONT_PATH, SOURCE_FONT_SIZE)

    text_area_left = LOGO_PADDING + accent_bar_width + 30
    text_area_right = OUTPUT_SIZE[0] - LOGO_PADDING
    text_area_width = text_area_right - text_area_left

    wrapped_headline = _wrap_text(headline, headline_font, text_area_width, draw)
    if len(wrapped_headline) > 5:
        headline_font = _load_font(HEADLINE_FONT_PATH, 54)
        wrapped_headline = _wrap_text(headline, headline_font, text_area_width, draw)

    headline_y = TOP_BAR_HEIGHT + 40
    for line in wrapped_headline:
        draw.text((text_area_left, headline_y), line, fill=TEXT_COLOR, font=headline_font)
        bbox = draw.textbbox((0, 0), line, font=headline_font)
        line_height = bbox[3] - bbox[1]
        headline_y += line_height + LINE_SPACING

    description_text = "Fresh update for your feed — built for AEKOVERA content."
    desc_y = headline_y + 24
    draw.text((text_area_left, desc_y), description_text, fill=SECONDARY_TEXT_COLOR, font=body_font)

    source_text = "Source: Google News"
    source_size = draw.textbbox((0, 0), source_text, font=source_font)
    source_position = (
        LOGO_PADDING,
        OUTPUT_SIZE[1] - BOTTOM_BAR_HEIGHT + (BOTTOM_BAR_HEIGHT - source_size[3]) // 2,
    )
    draw.text(source_position, source_text, fill=SECONDARY_TEXT_COLOR, font=source_font)

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_file, format="PNG")
    return str(output_file)
