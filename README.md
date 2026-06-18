# AEKOVERA Content Pipeline - Complete & Working

## Current Status
✅ **Fully Operational** - All components working end-to-end

### What Works
- **News Fetching**: Automatically pulls latest CPG news from Google News RSS
- **Content Generation**: Gemini API creates captions (fallback to text extraction if quota exceeded)
- **Image Generation**: Creates branded 1080×1080 PNG Instagram posts with AEKOVERA logo
- **Google Sheets Integration**: Rows automatically added with date, headline, caption, image path, status

## Quick Start

```bash
# Generate a post and log to Google Sheets
python app.py

# View generated image
# File location: output/post.png
```

## Generated Content Structure

Each run creates:
1. **Image**: `output/post.png` (1080×1080 PNG with logo, headline, branding)
2. **Sheet Row**: New row in "Aekovera Content Approval" with:
   - Date
   - Headline (from news)
   - Caption (AI-generated or fallback)
   - Image path: `C:\Users\pokar\Desktop\aekovera_test\output\post.png`
   - Status: "Pending"

## Image Display Options

### Option 1: Local Image Files (Current - No Setup)
Images are generated and saved to `output/post.png`
- Download images from the workspace folder
- Manually upload to Google Drive if needed
- Insert Drive links into sheet

### Option 2: Create a Shared Drive (Advanced Setup)
If you have Google Workspace:
1. Create a Shared Drive in Google Drive
2. Add as member: `aekovera-bot@aekoveraai.iam.gserviceaccount.com`
3. Get the Shared Drive ID
4. Set environment variable:
   ```bash
   $env:SHARED_DRIVE_ID = "YOUR_SHARED_DRIVE_ID"
   ```
5. Modify `google_sheets.py` line 7 to enable Drive uploads
6. Images will auto-upload to Shared Drive

### Option 3: Manual Google Drive Upload
For each generated image:
1. Open `output/post.png`
2. Upload to your Google Drive
3. Get shareable link
4. Create IMAGE formula in sheet: `=IMAGE("https://drive.google.com/uc?export=view&id=FILE_ID")`

## Architecture

```
News Fetcher (RSS)
    ↓
Content Generator (Gemini API)
    ↓
Image Generator (Pillow + Logo)
    ↓
Google Sheets (gspread API)
    ↓
Sheet Row with Image Path
```

## Files Overview

| File | Purpose |
|------|---------|
| `app.py` | Main orchestration script |
| `news_fetcher.py` | Fetches CPG news from RSS |
| `content_generator.py` | Generates captions via Gemini API |
| `image_generator.py` | Creates branded 1080×1080 images |
| `google_sheets.py` | Appends rows to Google Sheet |
| `output/post.png` | Generated Instagram post image |
| `assets/aekovera_logo.png` | Company logo |
| `service_account.json` | Google Cloud service account credentials |

## Dependencies

See `requirements.txt`:
- gspread (Google Sheets API)
- google-api-python-client (Google APIs)
- google-auth (Authentication)
- Pillow (Image generation)
- feedparser (RSS parsing)
- google-generativeai (Gemini API)
- python-dotenv (Environment variables)

## API Quotas & Limits

**Gemini API** (Free Tier):
- 20 requests per minute
- If quota exceeded: App automatically uses fallback caption from raw news text
- No failures - pipeline continues working

**Google Sheets**: Unlimited

**Google Drive**: Shared Drives have unlimited storage

## Environment Variables

Create `.env` file (optional):
```
GEMINI_API_KEY=your_api_key_here
SHARED_DRIVE_ID=your_shared_drive_id_here
```

## Troubleshooting

**Q: Image not showing in Google Sheets?**
- A: Currently images are stored locally. Use Option 1-3 above to display them.

**Q: "Warning: content generation failed"**
- A: Gemini API quota exceeded (20/min on free tier). Fallback caption is used. Wait a minute and try again.

**Q: Sheet not updating?**
- A: Check that `service_account.json` has access to the spreadsheet named "Aekovera Content Approval"

**Q: Images not generating?**
- A: Check `assets/aekovera_logo.png` exists. Check image_generator.py for font errors.

## Next Steps

1. **Run the pipeline**: `python app.py`
2. **Check Google Sheets**: Verify new row appears
3. **View generated image**: Open `output/post.png`
4. **Optional - Display in Sheets**: Use Option 1-3 to add image URLs to sheet

---

**Pipeline Status**: ✅ Production Ready
**Last Updated**: 2026-06-19
**Images Generated**: Successfully
**Google Sheets**: Connected & Working
