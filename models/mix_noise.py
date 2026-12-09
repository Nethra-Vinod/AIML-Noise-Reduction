import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import glob, random
from utils.audio_utils import read_wav, write_wav
import numpy as np

os.makedirs("data/clean_prep", exist_ok=True)
os.makedirs("data/noisy", exist_ok=True)

SNR_LEVELS = [0, 3, 5, 10]

def mix(clean, noise, snr):
    clean_power = np.mean(clean**2)
    noise_power = np.mean(noise**2) + 1e-12
    target_noise_power = clean_power / (10**(snr/10))
    scale = np.sqrt(target_noise_power / noise_power)
    return clean + noise * scale

def main():
    clean_files = glob.glob("data/clean/*.wav")
    noise_files = glob.glob("data/noise/*.wav")

    for cf in clean_files:
        base = os.path.basename(cf).replace(".wav","")
        clean, sr = read_wav(cf)

        for snr in SNR_LEVELS:
            noise_file = random.choice(noise_files)
            noise, _ = read_wav(noise_file)

            if len(noise) < len(clean):
                noise = np.tile(noise, int(len(clean)/len(noise))+1)
            noise = noise[:len(clean)]

            noisy = mix(clean, noise, snr)

            write_wav(f"data/clean_prep/{base}_s{snr}.wav", clean, sr)
            write_wav(f"data/noisy/{base}_s{snr}.wav", noisy, sr)

    print("Paired training data created!")

if __name__ == "__main__":
    main()
