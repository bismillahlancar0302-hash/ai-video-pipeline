# ai5_notifier.py — AI 5: Notifikasi & Persetujuan via Telegram
 import os
 import requests
 import sys
 BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")
 CHAT_ID = os.environ.get("CHAT_ID")
 # Cek apakah variabel lingkungan sudah diset
 if not BOT_TOKEN:
     print("❌ ERROR: TELEGRAM_TOKEN belum diset di variabel lingkungan!")
     sys.exit(1)
 if not CHAT_ID:
     print("❌ ERROR: CHAT_ID belum diset di variabel lingkungan!")
     sys.exit(1)
 def send_to_telegram(content_id, title):
     """Kirim naskah ke Telegram dengan tombol pilihan"""
     text = f"""🔍 NASKAH SIAP DIPERIKSA
 📌 Judul: {title}
 🆔 ID: {content_id}
 Silakan baca naskah yang sudah dikirim terpisah.
 Pilih tindakan:"""
     keyboard = {
         "inline_keyboard": [
             [
                 {"text": "✅ Setuju — Lanjutkan", "callback_data": f"approve:{content_id}"},
                 {"text": "❌ Revisi", "callback_data": f"revisi:{content_id}"}
             ]
         ]
     }
     
     url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
     response = requests.post(url, json={
         "chat_id": CHAT_ID,
         "text": text,
         "reply_markup": keyboard
     })
     
     if response.ok:
         print("✅ Notifikasi terkirim ke Telegram!")
         return True
     else:
         print(f"❌ Gagal kirim: {response.text}")
         return False
 def send_script_text(text):
     """Kirim isi naskah ke Telegram"""
     max_len = 4000
     chunks = [text[i:i+max_len] for i in range(0, len(text), max_len)]
     
     for i, chunk in enumerate(chunks, 1):
         msg = f"📝 NASKAH (bagian {i}/{len(chunks)}):\n\n{chunk}"
         url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
         requests.post(url, json={
             "chat_id": CHAT_ID,
             "text": msg
         })
 if __name__ == "__main__":
     content_id = os.environ.get("CONTENT_ID", "#001")
     title = os.environ.get("JUDUL", "Judul Percobaan")
     
     try:
         with open("naskah.txt", "r", encoding="utf-8") as f:
             naskah = f.read()
     except:
         naskah = "Naskah belum tersedia."
     
     print("📤 Mengirim ke Telegram...")
     send_script_text(naskah)
     send_to_telegram(content_id, title)
     print("🎉 AI 5 selesai!")
