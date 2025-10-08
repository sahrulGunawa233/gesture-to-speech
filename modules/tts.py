import asyncio
import edge_tts
import os
import pygame
import time

# Ubah ke True kalau mau pakai file unik (temp_12345.mp3)
USE_UNIQUE_FILE = False  

async def _speak(text):
    os.makedirs("assets", exist_ok=True)

    # Tentukan nama file
    if USE_UNIQUE_FILE:
        file_path = f"assets/temp_{int(time.time())}.mp3"
    else:
        file_path = "assets/temp.mp3"
        # Hapus file lama kalau ada
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except PermissionError:
                print("[WARNING] File masih dipakai, coba lagi...")
                return

    # Generate TTS
    communicate = edge_tts.Communicate(text, "id-ID-ArdiNeural")
    await communicate.save(file_path)

    # Play dengan pygame
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    # Tunggu sampai selesai
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    # Tutup mixer biar file tidak terkunci
    pygame.mixer.quit()

def speak(text):
    asyncio.run(_speak(text))
