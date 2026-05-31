# 🎙️ Code-Switching Speech-to-Speech System (ID–EN–AR)

## 📌 Deskripsi Proyek

Proyek ini merupakan sistem **voice assistant berbasis Speech-to-Speech pipeline** yang mampu menangani percakapan **multilingual dan code-switching** antara Bahasa Indonesia, Bahasa Inggris, dan Bahasa Arab.

Sistem dibangun menggunakan arsitektur modular:

**Speech-to-Text (Whisper.cpp) → Text Processing → Language Tagging → Large Language Model (Gemini 2.5 Flash) → Text-to-Speech (Coqui TTS)**

Evaluasi sistem dilakukan menggunakan metrik:
- Word Error Rate (WER)
- Character Error Rate (CER)

---

## 🚀 Fitur Utama

- 🎤 Speech-to-Text menggunakan Whisper.cpp (multilingual)
- 🧹 Text normalization dan preprocessing
- 🌐 Language tagging (ID / EN / AR)
- 🧠 Response generation dengan Gemini 2.5 Flash
- 🔊 Text-to-Speech menggunakan Coqui TTS
- 🖥️ Interface interaktif menggunakan Gradio
- 📊 Evaluasi otomatis WER & CER
- 🧪 Pipeline testing end-to-end

---

## 🧠 Arsitektur Sistem

Audio Input  
→ Speech-to-Text (Whisper.cpp)  
→ Text Processing (Normalization)  
→ Language Tagging (ID / EN / AR)  
→ Large Language Model (Gemini 2.5 Flash)  
→ Text-to-Speech (Coqui TTS)  
→ Audio Output  

---

## 📁 Struktur Project

voice-cs-system/
│
├── app/
│   ├── stt.py
│   ├── llm.py
│   ├── tts.py
│   ├── utils.py
│   ├── pipeline.py
│   ├── gemini_client.py
│   └── main.py
│
├── gradio_app/
│   └── main.py
│
├── data/
│   └── corpus/
│
├── experiments/
│   ├── ground_truth.csv
│   ├── results.csv
│   └── evaluation.csv
│
├── models/
│   └── whisper.cpp
│
├── test_pipeline.py
├── test_stt.py
├── test_llm.py
├── test_tts.py
├── test_gemini.py
├── analysis_pipeline.py
│
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙️ Instalasi

### Clone Repository
git clone https://github.com/haikalaulia/voice-cs-system.git  
cd voice-cs-system  

---

### Buat Virtual Environment
python -m venv env  

Aktifkan (Windows):
env\Scripts\activate  

---

### Install Dependencies
pip install -r requirements.txt  

---

## 🔐 Environment Setup

Buat file `.env` di root folder:

GEMINI_API_KEY=your_api_key_here  
GEMINI_MODEL=gemini-2.5-flash  

⚠️ Jangan upload `.env` ke GitHub

---

## ▶️ Cara Menjalankan Sistem

### 1. Jalankan GUI (Gradio)
python gradio_app/main.py  

Buka:
http://127.0.0.1:7860  

---

### 2. Test Pipeline End-to-End
python test_pipeline.py  

---

### 3. Evaluasi STT (WER & CER)
python analysis_pipeline.py  

Output:
- Word Error Rate (WER)
- Character Error Rate (CER)
- Analisis error per audio

---

## 🧪 Dataset

Dataset terdiri dari:
- 10 audio code-switching (ID–EN–AR)
- Format WAV
- Ground truth tersedia di experiments/ground_truth.csv

---

## 📊 Evaluasi Sistem

Evaluasi menggunakan:

- WER (Word Error Rate)
- CER (Character Error Rate)

Karakteristik dataset:
- Code-switching ringan
- Code-switching kompleks
- Transliteration Arabic speech

---

## ⚠️ Limitasi Sistem

- Error tinggi pada transliterasi Bahasa Arab
- TTS kurang natural pada multilingual speech
- Latency tinggi karena pipeline sequential
- Whisper sensitif terhadap noise & campuran bahasa kompleks

---

## 🧩 Teknologi yang Digunakan

- Python 3.10+
- Whisper.cpp (STT)
- Gemini 2.5 Flash (LLM)
- Coqui TTS
- Gradio (UI)
- Regex-based NLP preprocessing

---

## 📌 Kesimpulan

Sistem berhasil membangun pipeline speech-to-speech end-to-end untuk percakapan multilingual dengan code-switching. Sistem mampu memproses audio hingga menghasilkan output suara, namun masih memiliki keterbatasan pada data transliterasi Arab dan latency pipeline.

---

## 👨‍💻 Author

Haikal Aulia  
Informatika – Universitas Syiah Kuala  
2026  

---

## 📜 License

For academic use only.
