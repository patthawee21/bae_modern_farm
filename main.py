import os
import gspread
import pandas as pd
from google.oauth2.service_account import Credentials
from gspread.exceptions import APIError, SpreadsheetNotFound
import time

SA_PATH = os.getenv("GOOGLE_SA_PATH", "sa.json")
SHEET_ID = os.getenv("GOOGLE_SHEET_ID", "1xuZh9cBGxoP9LtHtcQ-wQbqPqRXeSISEkrlyGEjcnBc")
WORKSHEET_GID = 0

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

try:
    credentials = Credentials.from_service_account_file(SA_PATH, scopes=scope)
    gc = gspread.authorize(credentials)
    
    spreadsheet = gc.open_by_key(SHEET_ID)
    worksheet = spreadsheet.get_worksheet_by_id(WORKSHEET_GID)
    
    raw_data = worksheet.get_all_values()
    
    if not raw_data:
        print("ไม่พบข้อมูลใน Worksheet")
    else:
        while True:
            print(worksheet.get("A1")[0][0])  # แสดงค่าของเซลล์ A1
            time.sleep(30)
            worksheet.update_acell('B1', worksheet.get("A1")[0][0])

except FileNotFoundError:
    print(f"ไม่พบไฟล์ Service Account ที่พาธ: {SA_PATH}")
except SpreadsheetNotFound:
    print(f"ไม่พบ Spreadsheet ID: {SHEET_ID} หรือ Service Account ไม่มีสิทธิ์เข้าถึง")
except APIError as e:
    print(f"เกิดข้อผิดพลาดจากการเรียกใช้ Google API: {e}")
except Exception as e:
    print(f"เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")