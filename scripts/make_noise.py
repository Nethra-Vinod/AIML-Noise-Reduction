import numpy as np
import soundfile as sf
import os

os.makedirs("data/noise", exist_ok=True)
sr = 16000
duration = 5

def pink_noise(n):
    white = np.random.randn(n)
    b = np.array([0.049922, -0.095993, 0.050612, -0.004408])
    a = np.array([1, -2.494956, 2.017265, -0.522189])
    return np.convolve(white, b, mode="same")

for i in range(1, 5):
    noise = pink_noise(sr * duration)
    noise /= np.max(np.abs(noise))
    sf.write(f"data/noise/noise_{i}.wav", noise, sr)

print("Improved noise generated!")
