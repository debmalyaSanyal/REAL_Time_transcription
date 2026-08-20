# 🎙️ Offline AI Meeting Assistant

An **offline, real-time AI meeting assistant** that captures microphone and system audio, processes the audio locally, detects speech, transcribes conversations using **Faster-Whisper**, filters transcription noise and hallucinations, and continuously saves the transcript.

The entire transcription pipeline runs locally without sending meeting audio to external APIs.

---

## ✨ Features

* 🎤 **Microphone transcription**
* 🔊 **System audio transcription**
* 🧠 **Faster-Whisper** powered speech recognition
* ⚡ **GPU acceleration with CUDA**
* 🗣️ **Silero Voice Activity Detection**
* 🔇 Silence and unwanted-audio filtering
* 🎧 Adaptive **echo suppression**
* 📈 Automatic Gain Control (AGC)
* 🎚️ Audio normalization and filtering
* 🔁 Duplicate transcription detection
* 🧹 Whisper hallucination filtering
* 🌍 Automatic language detection
* 🔒 Optional language locking after the first reliable detection
* 🧵 Multi-threaded audio processing
* 📝 Real-time transcript logging
* ⏱️ Timestamped transcript output
* 💻 Fully local/offline inference

---

## 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │   Microphone Input  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Audio Engine     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Audio Preprocessing │
                    │                     │
                    │ • DC Removal        │
                    │ • High-pass Filter  │
                    │ • AGC               │
                    │ • Echo Suppression │
                    │ • Normalization     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Silero VAD      │
                    │ Speech Detection     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Faster-Whisper   │
                    │                     │
                    │  large-v3-turbo     │
                    │  CUDA / GPU         │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Post Processing   │
                    │                     │
                    │ • Duplicate removal │
                    │ • Hallucination     │
                    │   filtering         │
                    │ • Text cleanup      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Transcript Logger   │
                    │                     │
                    │ transcript.txt      │
                    └─────────────────────┘


                    ┌─────────────────────┐
                    │   System Audio      │
                    └──────────┬──────────┘
                               │
                               └──────► Same Processing Pipeline
```

---

## 🔥 How It Works

The application runs two audio engines simultaneously:

1. **Microphone audio**
2. **System/loopback audio**

Both streams are collected at **48 kHz** and processed in real time.

The audio processing pipeline performs:

```text
Audio Capture
     ↓
Stereo → Mono
     ↓
DC Removal
     ↓
High-pass Filtering
     ↓
Echo Suppression
     ↓
Automatic Gain Control
     ↓
Clipping Protection
     ↓
Normalization
     ↓
Resampling 48 kHz → 16 kHz
     ↓
Silero VAD
     ↓
Faster-Whisper
     ↓
Text Cleaning
     ↓
Duplicate / Hallucination Filtering
     ↓
Transcript
```

---

## 🧠 AI Components

### Faster-Whisper

The project uses:

```text
large-v3-turbo
```

with:

```text
CUDA
int8_float16
```

for GPU-accelerated local transcription.

Faster-Whisper provides the speech-to-text engine while also returning detected language and language confidence.

---

### Silero VAD

Silero Voice Activity Detection is used to determine whether an audio segment contains actual speech.

This prevents the transcription model from processing large amounts of silence or irrelevant audio.

---

### Echo Suppression

The system monitors both microphone and system audio.

When system audio is detected, the microphone signal can be attenuated to reduce the possibility of the assistant transcribing audio played through the speakers.

The project also contains a dedicated adaptive echo cancellation module with:

* Speaker energy estimation
* Microphone energy estimation
* Double-talk detection
* Adaptive suppression
* Smooth gain transitions

---

## 📂 Project Structure

```text
Final Project/
│
├── main.py                 # Application entry point
├── config.py               # Central configuration
│
├── audio_engine.py         # Real-time audio capture
├── audio_processor.py      # Audio preprocessing pipeline
├── aec.py                  # Adaptive echo cancellation
├── vad.py                  # Silero Voice Activity Detection
│
├── transcriber.py          # Faster-Whisper transcription
├── postprocess.py          # Transcript cleanup
├── logger.py               # Console + file logging
├── utils.py                # Utility functions
│
├── requirements.txt        # Python dependencies
├── transcript.txt          # Generated transcript
│
├── models/                 # Local model files
│
└── .vscode/
    └── settings.json
```

---

## ⚙️ Configuration

Most application settings are controlled through `config.py`.

### Audio

```python
INPUT_SAMPLE_RATE = 48000
WHISPER_SAMPLE_RATE = 16000

MIC_CHANNELS = 1
SYSTEM_CHANNELS = 2

BUFFER_SECONDS = 3
```

### Whisper

```python
WHISPER_MODEL = "large-v3-turbo"

WHISPER_DEVICE = "cuda"

WHISPER_COMPUTE_TYPE = "int8_float16"
```

### Language Detection

```python
AUTO_LANGUAGE = True
LOCK_LANGUAGE_AFTER_FIRST_SEGMENT = True
LANGUAGE_CONFIDENCE = 0.95
```

### Duplicate Filtering

```python
ENABLE_DUPLICATE_FILTER = True
SIMILARITY_THRESHOLD = 0.92
```

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

---

## 2. Create a virtual environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🎮 GPU Requirements

For the default configuration, the project expects an NVIDIA GPU with CUDA support.

The default configuration uses:

```python
WHISPER_DEVICE = "cuda"
WHISPER_COMPUTE_TYPE = "int8_float16"
```

If you want to run the project on CPU, modify `config.py`:

```python
WHISPER_DEVICE = "cpu"
WHISPER_COMPUTE_TYPE = "int8"
```

CPU inference will generally be slower than GPU inference.

---

# 🎧 Audio Device Configuration

The project captures both microphone and system audio.

Configure the device IDs in `config.py`:

```python
MIC_DEVICE = 9
SYSTEM_DEVICE = 11
```

The device IDs are machine-dependent.

To inspect available devices, run:

```python
import sounddevice as sd

print(sd.query_devices())
```

Then update:

```python
MIC_DEVICE = YOUR_MIC_DEVICE
SYSTEM_DEVICE = YOUR_SYSTEM_AUDIO_DEVICE
```

> **Important:** Device IDs can change when USB microphones, headphones, virtual audio devices, or other audio hardware are connected.

---

# ▶️ Running the Application

Start the assistant with:

```bash
python main.py
```

You should see output similar to:

```text
============================================================
Offline AI Meeting Assistant
2.0 Production
============================================================

Transcript Initialized

[SUCCESS] Meeting assistant running.
```

The application will then continuously capture and process audio.

Press:

```text
Ctrl + C
```

to stop the assistant.

---

# 📝 Transcript Output

The generated transcript is saved to:

```text
transcript.txt
```

Entries contain the timestamp, audio source, detected language, and transcription.

Example:

```text
[14:32:08] [MIC] [en] We need to finish the project by Friday.
[14:32:14] [SYSTEM] [en] The next presentation will start at three.
```

---

# 🧹 Transcript Cleaning

The project contains multiple layers of transcript cleanup.

### Duplicate words

```text
"we we need to start"
```

becomes:

```text
"We need to start."
```

### Repeated phrases

Repeated transcription fragments are removed to reduce streaming duplication.

### Hallucination filtering

Common Whisper hallucinations and irrelevant phrases such as:

```text
thank you for watching
subscribe
captions
subtitles
music
```

are filtered.

### Duplicate sentence detection

Highly similar consecutive sentences are discarded using similarity-based filtering.

---

# ⚡ Performance Pipeline

The application is designed around a streaming, multi-threaded architecture.

```text
Audio Thread
     │
     ├── Microphone Producer
     │
     └── System Audio Producer
                │
                ▼
          Shared Task Queue
                │
                ▼
          Worker Threads
                │
                ▼
      Audio Processing + VAD
                │
                ▼
          Whisper Inference
                │
                ▼
        Post Processing
                │
                ▼
           Transcript
```

This allows audio capture and transcription to operate independently rather than blocking the audio input while the AI model is processing.

---

# 🔐 Privacy

This project is designed for **local/offline transcription**.

Meeting audio is processed locally using installed models instead of being uploaded to a cloud transcription API.

This makes the architecture useful for scenarios where meeting audio should remain on the local machine.

> Note: third-party model/package downloads during installation are separate from runtime transcription.

---

# 🛠️ Technologies Used

| Technology            | Purpose                     |
| --------------------- | --------------------------- |
| Python                | Core application            |
| Faster-Whisper        | Speech-to-text              |
| CTranslate2           | Whisper inference backend   |
| PyTorch               | GPU/AI runtime              |
| Silero VAD            | Speech detection            |
| SoundDevice           | Audio capture               |
| NumPy                 | Audio processing            |
| SciPy                 | Digital signal processing   |
| Librosa               | Audio utilities             |
| Sentence Transformers | NLP capabilities            |
| RapidFuzz             | Text similarity             |
| Loguru                | Logging                     |
| Rich                  | Console output              |
| PyAnnote Audio        | Speaker diarization support |
| python-docx           | Document export support     |
| ReportLab             | PDF export support          |
| OpenPyXL              | Excel export support        |

---

# 🔮 Planned Features

The configuration already contains extension points for several future capabilities:

* [ ] Speaker diarization
* [ ] Meeting summarization
* [ ] Automatic action-item extraction
* [ ] Keyword extraction
* [ ] Named Entity Recognition
* [ ] Sentiment analysis
* [ ] Vector database integration
* [ ] Real-time search
* [ ] PDF transcript export
* [ ] DOCX transcript export
* [ ] Translation
* [ ] Meeting analytics
* [ ] Speaker identification
* [ ] Web-based dashboard

---

# 🧪 Project Status

**Current version:** `2.0 Production`

The current implementation focuses on:

* Real-time audio capture
* Local speech recognition
* GPU-accelerated inference
* Voice activity detection
* Audio preprocessing
* Echo suppression
* Transcript cleanup
* Duplicate filtering
* Local transcript storage

Additional meeting intelligence features are planned for future versions.

---

# 🤝 Contributing

Contributions, ideas, and improvements are welcome.

A typical contribution workflow:

```bash
git checkout -b feature/your-feature
```

Make your changes, test them locally, then create a pull request.

---

# 📜 License

Add your preferred license here.

For example:

```text
MIT License
```

If you choose the MIT License, add a `LICENSE` file to the repository containing the full license text.

---

# 👨‍💻 Author

**Debmalya Sanyal**

Computer Science & AI/ML enthusiast focused on:

* Artificial Intelligence
* Machine Learning
* Generative AI
* Computer Vision
* Speech AI
* Real-time AI systems

---

## ⭐ If You Find This Project Useful

Give the repository a ⭐ on GitHub and feel free to contribute improvements.

---

## 📌 Project Highlights

```text
🎤 Real-time microphone transcription
🔊 System audio transcription
🧠 Local Faster-Whisper inference
⚡ CUDA GPU acceleration
🗣️ Silero VAD
🎧 Echo suppression
🧹 Hallucination filtering
🔁 Duplicate detection
🌍 Automatic language detection
📝 Live transcript generation
🔐 Offline-first architecture
```

::: 
