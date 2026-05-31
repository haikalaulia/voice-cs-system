from app.tts import text_to_speech

audio = text_to_speech(
    "Halo bro, sistem speech to speech berhasil dibuat"
)

print("Audio saved:", audio)