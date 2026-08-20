# 🎙️ Real-Time AI Meeting Transcription

A **real-time, local speech-to-text system** built with Python and Faster-Whisper that captures both **microphone audio** and **system/meeting audio** simultaneously and converts them into live text.

The project is designed for meeting transcription where you want to distinguish between **your own speech** and **audio coming from the meeting/system** without relying on cloud transcription APIs.

---

## 🚀 Features

* 🎤 Real-time microphone transcription
* 🔊 Real-time system/meeting audio transcription
* 🧠 Faster-Whisper speech recognition
* ⚡ NVIDIA CUDA GPU acceleration
* 🎧 Separate audio streams for microphone and system audio
* 🔄 Real-time audio buffering with queues
* 🧵 Multi-threaded transcription
* 🔉 48 kHz audio capture
* 🎚️ Audio resampling to 16 kHz for Whisper
* 🗣️ Whisper VAD filtering
* 📝 Live transcription directly in the terminal
* 🔒 Local inference without sending audio to a cloud transcription API

---

# 🧠 How It Works

The application listens to two independent audio sources:

```text
                 ┌──────────────────────┐
                 │    Microphone        │
                 └──────────┬───────────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  Mic Queue    │
                    └───────┬───────┘
                            │
                            ▼
                     ┌────────────┐
                     │ Transcriber│
                     └─────┬──────┘
                           │
                           ▼
                    [YOU] Transcript


                 ┌──────────────────────┐
                 │ System / Meeting     │
                 │ Audio                │
                 └──────────┬───────────┘
                            │
                            ▼
                    ┌───────────────┐
                    │ System Queue  │
                    └───────┬───────┘
                            │
                            ▼
                     ┌────────────┐
                     │ Transcriber│
                     └─────┬──────┘
                           │
                           ▼
                  [MEETING] Transcript
```

Each audio source has its own queue and transcription thread.

The basic pipeline is:

```text
Audio Capture
      ↓
Audio Buffer
      ↓
Stereo / Mono Processing
      ↓
Resampling 48 kHz → 16 kHz
      ↓
Faster-Whisper
      ↓
VAD Filtering
      ↓
Live Transcript
```

---

# 🤖 AI Model

The project currently uses:

```text
Faster-Whisper
Model: small
Device: CUDA
Compute Type: float16
```

The model is initialized as:

```python
model = WhisperModel(
    "small",
    device="cuda",
    compute_type="float16"
)
```

This allows the transcription workload to run on an NVIDIA GPU rather than entirely on the CPU.

---

# 🎤 Dual Audio Transcription

One of the main ideas behind this project is processing two audio streams independently.

### Microphone

Your microphone is assigned the label:

```text
YOU
```

Example:

```text
[YOU] We should complete the project by Friday.
```

### System / Meeting Audio

System audio is assigned the label:

```text
MEETING
```

Example:

```text
[MEETING] The next meeting will start at three.
```

This makes it possible to keep your speech and meeting audio logically separated during transcription.

---

# ⚙️ Current Audio Configuration

The current implementation uses:

```python
SAMPLE_RATE = 48000
CHUNK_DURATION = 2
```

Audio is captured at 48 kHz and then resampled to 16 kHz before being passed to Whisper.

For example:

```python
target_length = int(
    len(audio) * 16000 / 48000
)
```

---

# 🗣️ Voice Activity Detection

The transcription pipeline can use Whisper's built-in VAD filtering:

```python
segments, info = model.transcribe(
    audio,
    beam_size=3,
    vad_filter=True
)
```

This helps prevent unnecessary transcription of silent sections of the audio.

---

# 🧵 Multi-Threaded Architecture

The microphone and system audio streams are processed independently using background threads.

```text
                 Main Process
                      │
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
   Microphone Thread       System Audio Thread
          │                       │
          ▼                       ▼
     Mic Queue               System Queue
          │                       │
          ▼                       ▼
   Transcription            Transcription
      Thread                    Thread
          │                       │
          └───────────┬───────────┘
                      ▼
                Live Output
```

This prevents the audio capture callbacks from having to perform the comparatively expensive Whisper inference directly.

---

# 📂 Repository Structure

The repository contains several implementations and experiments developed while building the real-time transcription system.

```text
REAL_Time_transcription/
│
├── 1.py
├── e.py
├── extra.py
│
├── realtime_transcription.py
├── Real_time_meeting.py
│
├── test_stereo.py
├── test_whisper.py
│
├── Final Project.zip
│
└── README.md
```

### Important files

| File                        | Description                                                            |
| --------------------------- | ---------------------------------------------------------------------- |
| `realtime_transcription.py` | Real-time dual-stream transcription implementation                     |
| `Real_time_meeting.py`      | Meeting transcription implementation with microphone/system separation |
| `test_whisper.py`           | Whisper model testing                                                  |
| `test_stereo.py`            | Stereo audio testing                                                   |
| `Final Project.zip`         | Project archive containing the fuller implementation                   |
| `1.py`, `e.py`, `extra.py`  | Supporting experiments and development scripts                         |

---

# 🛠️ Tech Stack

| Technology     | Purpose                   |
| -------------- | ------------------------- |
| Python         | Main programming language |
| Faster-Whisper | Speech recognition        |
| CTranslate2    | Whisper inference backend |
| PyTorch        | GPU acceleration          |
| SoundDevice    | Real-time audio capture   |
| NumPy          | Audio data processing     |
| SciPy          | Audio resampling          |
| CUDA           | GPU inference             |

---

# 💻 Requirements

## Hardware

Recommended:

* NVIDIA GPU with CUDA support
* Microphone
* System audio / loopback / Stereo Mix capability
* At least several GB of RAM for local model inference

The current development configuration was built around an NVIDIA GPU and CUDA-based Whisper inference.

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/debmalyaSanyal/REAL_Time_transcription.git
cd REAL_Time_transcription
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install faster-whisper sounddevice numpy scipy
```

For a CUDA-enabled setup, make sure the appropriate NVIDIA drivers and CUDA-compatible PyTorch/CTranslate2 environment are installed.

---

# 🎧 Configure Audio Devices

The scripts currently use device IDs such as:

```python
MIC_DEVICE = 9
SYSTEM_DEVICE = 11
```

These IDs are specific to the development machine and may be different on yours.

Check your available devices with:

```python
import sounddevice as sd

print(sd.query_devices())
```

Then replace:

```python
MIC_DEVICE = 9
SYSTEM_DEVICE = 11
```

with the appropriate device indexes.

---

# ▶️ Running the Project

For the current real-time transcription implementation:

```bash
python realtime_transcription.py
```

Or run the meeting-oriented implementation:

```bash
python Real_time_meeting.py
```

Once the application starts, you should see:

```text
Loading Whisper on RTX 2050...
Whisper Ready
Listening...
```

As speech is detected, transcription appears in the terminal:

```text
[YOU] Hello everyone, let's start the meeting.

[MEETING] Good morning everyone.

[YOU] Today we are going to discuss the project.
```

---

# 📝 Example Output

```text
Listening...

[YOU] Hello everyone.

[MEETING] Good morning.

[YOU] Let's start with the project update.

[MEETING] The model is almost ready.

[YOU] Great, let's discuss the remaining tasks.
```

The `[YOU]` and `[MEETING]` labels allow the output to remain understandable even while both streams are being processed continuously.

---

# 🔬 Development Journey

This repository represents the development process of a real-time transcription system.

The project evolved through multiple experiments involving:

```text
Audio Device Detection
        ↓
Microphone Capture
        ↓
Stereo Audio Testing
        ↓
Whisper Testing
        ↓
Real-Time Buffering
        ↓
Dual Audio Streams
        ↓
Multi-Threaded Transcription
        ↓
Meeting Transcription
```

The repository therefore contains several experimental scripts in addition to the primary implementations.

---

# 🔮 Future Improvements

The project can be extended into a complete AI meeting assistant.

Planned improvements include:

* [ ] Speaker diarization
* [ ] Speaker identification
* [ ] Automatic meeting summarization
* [ ] Action-item extraction
* [ ] Meeting notes generation
* [ ] Timestamped transcript files
* [ ] DOCX/PDF transcript export
* [ ] Real-time web dashboard
* [ ] Keyword detection
* [ ] Sentiment analysis
* [ ] Question/answer over meeting transcripts
* [ ] RAG-based meeting search
* [ ] Automatic task extraction
* [ ] Multilingual translation
* [ ] Improved echo cancellation
* [ ] Better microphone/system-audio synchronization

---

# 🔐 Privacy

The core transcription pipeline is designed to run locally.

Audio is captured from the local machine and processed using a locally loaded Faster-Whisper model rather than being sent to a remote transcription service.

This makes the project suitable as a foundation for privacy-sensitive meeting transcription systems.

---

# ⚠️ Current Limitations

Because this is a real-time audio project, behavior depends heavily on the local audio setup.

Potential issues include:

* Audio device indexes changing
* Stereo Mix not being available
* Different sample rates between devices
* GPU/CUDA configuration problems
* High GPU memory usage
* Background noise affecting transcription
* Echo between microphone and system audio
* Transcription latency depending on chunk size and hardware

The project should therefore be considered a development-stage real-time transcription system rather than a finished commercial meeting platform.

---

# 🌟 Why This Project?

The goal is to move beyond simple speech-to-text and build the foundation for a **local AI meeting assistant** capable of understanding an entire conversation in real time.

The core idea is:

```text
Hear
 ↓
Transcribe
 ↓
Separate
 ↓
Understand
 ↓
Summarize
 ↓
Assist
```

Future versions can build intelligent meeting features directly on top of the real-time transcription layer.

---

# 👨‍💻 Author

**Debmalya Sanyal**

AI/ML & Computer Science enthusiast interested in:

* Artificial Intelligence
* Machine Learning
* Generative AI
* Computer Vision
* Speech AI
* Real-Time AI Systems

GitHub:
https://github.com/debmalyaSanyal

---

# ⭐ Support

If you find this project useful, consider giving the repository a ⭐.

Repository:

https://github.com/debmalyaSanyal/REAL_Time_transcription
