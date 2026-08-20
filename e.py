import sounddevice as sd
import soundfile as sf

MIC_DEVICE = 9

print("Speak for 5 seconds...")

audio = sd.rec(
    int(5 * 48000),
    samplerate=48000,
    channels=2,
    dtype="float32",
    device=MIC_DEVICE
)

sd.wait()

sf.write(
    "mic_test.wav",
    audio,
    48000
)

print("Saved mic_test.wav")