import gradio as gr

from app.pipeline import process_audio


def run_pipeline(audio):

    result = process_audio(audio)

    return (
        result["normalized_text"],
        str(result["tags"]),
        result["response"],
        result["audio"]
    )


demo = gr.Interface(
    fn=run_pipeline,

    inputs=gr.Audio(
        type="filepath",
        label="Upload Audio"
    ),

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