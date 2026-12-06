# ai5_notifier.py — AI 5: Notifikasi & Persetujuan via Telegram
 import os
 import requests
 import sys
 BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")
 # Ganti dengan nomor ID Telegram kamu
 CHAT_ID = os.environ.get("CHAT_ID", "ISI_ID_KAMU_DI_SINI")
 def send_to_telegram(content_id, title):
     """Kirim naskah ke Telegram dengan tombol pilihan"""
     text = f"""🔍 NASKAH SIAP DIPERIKSA
 📌 Judul: {title}
 🆔 ID: {content_id}
 Silakan baca naskah yang sudah dikirim terpisah.
 Pilih tindakan:"""
     # Tombol pilihan di Telegram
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
     else:
         print(f"❌ Gagal kirim: {response.text}")
     
     return response.ok
 def send_script_text(text):
     """Kirim isi naskah ke Telegram"""
     # Bagi pesan jika terlalu panjang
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
     # Ambil data dari langkah sebelumnya
     content_id = os.environ.get("CONTENT_ID", "#001")
     title = os.environ.get("JUDUL", "Judul Percobaan")
     
     # Baca naskah yang sudah dibuat
     try:
         with open("naskah.txt", "r", encoding="utf-8") as f:
             naskah = f.read()
     except:
         naskah = "Naskah belum tersedia."
     
     print("📤 Mengirim ke Telegram...")
     send_script_text(naskah)
     send_to_telegram(content_id, title)
     print("🎉 AI 5 selesai!")
