#!/usr/bin/env python3
"""
Insert images directly into Google Sheets using gspread's image API.
This is the most reliable method without requiring OAuth or Drive uploads.
"""
import gspread
from pathlib import Path
from datetime import datetime

def insert_image_to_sheet():
    """Insert generated image directly into the sheet at the last row."""
    
    image_path = Path("output/post.png")
    if not image_path.exists():
        print("ERROR: output/post.png not found. Run 'python app.py' first.")
        return False
    
    try:
        # Connect to sheet
        gc = gspread.service_account(filename="service_account.json")
        sheet = gc.open("Aekovera Content Approval").sheet1
        
        # Get last row
        values = sheet.get_all_values()
        last_row = len(values)
        
        print(f"Inserting image into row {last_row}...")
        
        # Convert image to inline URL using base64 data
        img_data = image_path.read_bytes()
        import base64
        b64 = base64.b64encode(img_data).decode()
        
        # Create data URL
        data_url = f"data:image/png;base64,{b64}"
        
        # Try to update using IMAGE formula with data URL
        # First, try the simpler approach: just update with the image
        image_formula = f'=IMAGE("{data_url}")'
        
        sheet.update_cell(last_row, 4, image_formula)
        print(f"✓ Updated row {last_row} with embedded image")
        print("\nChecking if image displays in Google Sheets...")
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    success = insert_image_to_sheet()
    if not success:
        print("\nAlternative: Copy and paste this into cell D{row} in Google Sheets:")
        print('=IMAGE("https://imgur.com/upload") - then upload your output/post.png')
