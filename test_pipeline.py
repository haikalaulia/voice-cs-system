from app.pipeline import process_audio

hasil = process_audio(
    "models/whisper.cpp/samples/jfk.wav"
)

print(hasil)