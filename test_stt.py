from app.stt import transcribe

hasil = transcribe(
    "models/whisper.cpp/samples/jfk.wav"
)

print(hasil)