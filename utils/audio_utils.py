import soundfile as sf
import numpy as np
from scipy.signal import stft, istft

SAMPLE_RATE = 16000
HOP = 160
WIN = 400
NFFT = 512

def read_wav(path, sr=SAMPLE_RATE):
    x, r = sf.read(path)
    if x.ndim > 1:
        x = x.mean(axis=1)
    return x.astype("float32"), r

def write_wav(path, x, sr=SAMPLE_RATE):
    sf.write(path, x, sr)

def to_spec(x):
    _, _, Z = stft(x, SAMPLE_RATE, nperseg=WIN, noverlap=(WIN-HOP), nfft=NFFT)
    return np.abs(Z).T, np.angle(Z).T

def from_spec(mag, phase):
    Z = mag.T * np.exp(1j * phase.T)
    _, x = istft(Z, SAMPLE_RATE, nperseg=WIN, noverlap=(WIN-HOP), nfft=NFFT)

    # NORMALIZE OUTPUT
    if np.max(np.abs(x)) > 0:
        x = x / np.max(np.abs(x))

    return x

