import subprocess

WHISPER_PATH = r"models/whisper.cpp/build/bin/Release/whisper-cli.exe"
MODEL_PATH = r"models/whisper.cpp/ggml-large-v3-turbo.bin"


def transcribe(audio_path):

    command = [
        WHISPER_PATH,
        "-m", MODEL_PATH,
        "-f", audio_path,

        # penting
        "-l", "auto",

        # cegah English normalization bias
        "--prompt", "Transkripkan sesuai bahasa asli tanpa menerjemahkan."
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    output = result.stdout.strip()

    if not output:
        output = result.stderr.strip()

    return output