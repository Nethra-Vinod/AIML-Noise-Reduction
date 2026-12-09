import numpy as np

def snr_db(clean, den):
    clean = clean[:len(den)]
    signal = np.mean(clean**2)
    noise = np.mean((clean - den)**2) + 1e-12
    return 10 * np.log10(signal/noise)
