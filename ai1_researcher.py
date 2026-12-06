# ai1_researcher.py — AI 1: Riset & Pilih Topik
 import os
 import requests
 from google.oauth2 import service_account
 import gspread
 # Koneksi ke Google Sheets
 SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
 credentials = service_account.Credentials.from_service_account_info(
     eval(os.environ.get('GSPREAD_CREDENTIALS')), scopes=SCOPES
 )
 gc = gspread.authorize(credentials)
 SHEET_URL = os.environ.get('SHEET_URL')
 sheet = gc.open_by_url(SHEET_URL).sheet1
 def get_trending_topics():
     """Ambil topik yang sedang menarik dari sumber publik"""
     # Contoh daftar topik untuk niche sejarah — ganti sesuai topikmu
     topics = [
         "Kehilangan yang aneh di sejarah",
         "Penemuan yang mengubah dunia",
         "Peradaban kuno yang misterius",
         "Fakta sejarah yang jarang diketahui",
         "Bencana besar yang terlupakan"
     ]
     return topics
 def select_best_topic(topics):
     """Pilih topik terbaik — bisa ditambah AI nanti"""
     import random
     selected = random.choice(topics)
     return selected, f"Video tentang: {selected}"
 def save_to_sheets(topic, title):
     """Simpan topik ke database Google Sheets"""
     next_id = len(sheet.get_all_values())
     sheet.append_row([
         f"#{next_id:03d}",
         title,
         "PENDING_NASKAH",
         "", "", "", ""
     ])
     return f"#{next_id:03d}"
 if __name__ == "__main__":
     print("🔍 AI 1: Sedang mencari topik...")
     topics = get_trending_topics()
     topic, title = select_best_topic(topics)
     content_id = save_to_sheets(topic, title)
     print(f"✅ Topik terpilih: {title} (ID: {content_id})")
     print(f"TOPIK={topic}")
     print(f"JUDUL={title}")
     print(f"CONTENT_ID={content_id}")
