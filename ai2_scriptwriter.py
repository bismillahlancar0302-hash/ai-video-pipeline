# ai2_scriptwriter.py — AI 2: Penulis Naskah + Voice-over
 import os
 import asyncio
 import edge_tts
 import google.generativeai as genai
 # Konfigurasi
 GEMINI_KEY = os.environ.get("GEMINI_KEY")
 genai.configure(api_key=GEMINI_KEY)
 model = genai.GenerativeModel("gemini-2.0-flash")
 def write_script(topic, reference=""):
     """Minta AI menulis naskah"""
     prompt = f"""Kamu adalah penulis naskah dokumenter sejarah untuk YouTube.
 Tulis naskah video tentang: {topic}
 PANDUAN:
 - Hook 15 detik pertama HARUS mengejutkan / menarik perhatian
 - Gaya bahasa: santai tapi berwibawa, seperti penutur cerita yang ramah
 - Durasi sekitar 3–5 menit (sekitar 500–800 kata)
 - Struktur: Pembuka → Isi → Penutup dengan pertanyaan/ajakan
 - Akurat dan jangan mengarang fakta
 Referensi tambahan: {reference}
 Tulis naskahnya:"""
     response = model.generate_content(prompt)
     return response.text
 def generate_voice(text, output_file="voice.mp3"):
     """Ubah naskah menjadi suara — pakai Edge TTS gratis"""
     async def synth():
         # Pilih suara Indonesia yang natural
         voice = "id-ID-ArdiNeural"  # Suara pria
         # voice = "id-ID-GadisNeural"  # Suara wanita — ganti jika mau
         
         tts = edge_tts.Communicate(text, voice, rate="+0%")
         await tts.save(output_file)
         print(f"✅ Suara tersimpan: {output_file}")
     
     asyncio.run(synth())
     return output_file
 if __name__ == "__main__":
     # Baca topik dari variabel lingkungan / langkah sebelumnya
     TOPIC = os.environ.get("TOPIC", "Sejarah yang menarik")
     print(f"📝 AI 2: Menulis naskah untuk: {TOPIC}")
     
     naskah = write_script(TOPIC)
     print("✅ Naskah selesai!")
     print("-" * 40)
     print(naskah)
     print("-" * 40)
     
     # Simpan naskah ke file
     with open("naskah.txt", "w", encoding="utf-8") as f:
         f.write(naskah)
     
     # Buat suara
     print("🔊 Sedang membuat suara...")
     generate_voice(naskah)
     print("🎉 AI 2 selesai!")
