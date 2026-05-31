from gtts import gTTS


def text_to_speech(text, output_file="output.mp3"):

    tts = gTTS(
        text=text,
        lang="id"
    )

    tts.save(output_file)

    return output_file