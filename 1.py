from faster_whisper import WhisperModel

print("Loading model...")

model = WhisperModel(
    "small",
    device="cuda",
    compute_type="float16"
)

print("Transcribing...")

segments, info = model.transcribe(
    "mic_test.wav",
    vad_filter=False
)

print("Language:", info.language)

for seg in segments:
    print(seg.text)