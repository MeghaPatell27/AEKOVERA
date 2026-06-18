import os
import gspread
from datetime import datetime
from pathlib import Path

gc = gspread.service_account(filename="service_account.json")
sheet = gc.open("Aekovera Content Approval").sheet1

def save_post(headline: str, caption: str, image_path: str):
    today = datetime.now().strftime("%Y-%m-%d")
    
    if os.path.exists(image_path):
        abs_path = str(Path(image_path).resolve())
        image_cell = f"Image generated: {abs_path}"
    else:
        image_cell = image_path

    sheet.append_row([today, headline, caption, image_cell, "Pending"], value_input_option="USER_ENTERED")
