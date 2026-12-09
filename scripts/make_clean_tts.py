from gtts import gTTS
import os

os.makedirs("data/clean", exist_ok=True)

texts = [
    "hello this is a test sample",
    "the quick brown fox jumps over the lazy dog",
    "artificial intelligence is improving rapidly",
    "noise reduction helps produce clearer audio",
    "this dataset is generated automatically"
]

for i, sentence in enumerate(texts, start=1):
    tts = gTTS(sentence, lang='en')
    tts.save(f"data/clean/clean_{i:03d}.wav")

print("CLEAN speech files created!")
