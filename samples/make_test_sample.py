from gtts import gTTS
from pydub import AudioSegment
import soundfile as sf
import numpy as np

# 1. Generate speech using gTTS → saves as MP3
tts = gTTS("hello this is a test of the denoising model", lang='en')
tts.save("samples/test_clean.mp3")

# 2. Convert MP3 → WAV using pydub + ffmpeg
audio = AudioSegment.from_mp3("samples/test_clean.mp3")
audio = audio.set_frame_rate(16000).set_channels(1)
audio.export("samples/test_clean.wav", format="wav")

# 3. Load WAV into numpy
clean, sr = sf.read("samples/test_clean.wav")

# 4. Add synthetic noise
noise = np.random.randn(len(clean)) * 0.05
sf.write("samples/noisy.wav", clean + noise, sr)

print("Created VALID test_clean.wav and noisy.wav!")

