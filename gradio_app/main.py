import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import gradio as gr

from app.pipeline import process_audio


def run_pipeline(audio, mode):

    result = process_audio(audio, mode)

    return (
        result["normalized_text"],
        str(result["tags"]),
        result["response"],
        result["audio"]
    )


demo = gr.Interface(
    fn=run_pipeline,

    inputs=[
        gr.Audio(
            sources=["upload", "microphone"],
            type="filepath",
            label="Upload Audio"
        ),

        gr.Dropdown(
            choices=[
                "preserve",
                "translate_id",
                "translate_en"
            ],
            value="preserve",
            label="Response Mode"
        )
    ],

    outputs=[
        gr.Textbox(label="Normalized Transcript"),

        gr.Textbox(label="Language Tags"),

        gr.Textbox(label="AI Response"),

        gr.Audio(label="Speech Output")
    ],

    title="Multilingual Speech-to-Speech System",

    description="""
Speech → STT → Normalization → Tagging → Gemini → TTS
"""
)

demo.launch()