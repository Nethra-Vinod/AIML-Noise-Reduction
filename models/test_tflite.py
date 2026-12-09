import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tensorflow as tf
import numpy as np
from utils.audio_utils import read_wav, to_spec, from_spec
import soundfile as sf

# Load TFLite model
interpreter = tf.lite.Interpreter("models/model.tflite")
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Load noisy audio
noisy, sr = read_wav("samples/noisy.wav")

# Convert to spectrogram
mag, phase = to_spec(noisy)

CHUNK = 257  # model expects 257 time-frames
num_frames = mag.shape[0]

chunks_out = []

# Process in slices of 257 frames
for start in range(0, num_frames, CHUNK):
    end = start + CHUNK
    chunk = mag[start:end]

    # padding if final chunk is short
    if chunk.shape[0] < CHUNK:
        pad = np.zeros((CHUNK - chunk.shape[0], chunk.shape[1]))
        chunk = np.vstack([chunk, pad])

    x = chunk[np.newaxis, ..., np.newaxis].astype("float32")
    interpreter.set_tensor(input_details[0]["index"], x)
    interpreter.invoke()

    out_mag = interpreter.get_tensor(output_details[0]["index"])[0, ..., 0]
    chunks_out.append(out_mag)

# Join chunks back
full_mag = np.vstack(chunks_out)
full_mag = full_mag[:num_frames]  # trim extra padding

# Convert back to audio
denoised = from_spec(full_mag, phase)

# Save output
sf.write("samples/denoised.wav", denoised, sr)
print("✔ Denoised file saved at samples/denoised.wav")

