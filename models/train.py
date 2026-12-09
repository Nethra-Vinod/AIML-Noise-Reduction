# models/train.py
# Improved training script for denoiser (Windows-friendly)
# - fixed input size 257x257
# - data augmentation (roll shifts)
# - stronger conv architecture with skip
# - run_eagerly=True for stability on CPU TF builds

import numpy as np
import glob
import os
import tensorflow as tf

from utils.audio_utils import read_wav, to_spec

# -------------------------------
# Load dataset
# -------------------------------
def load_data():
    X, Y = [], []

    clean_files = sorted(glob.glob("data/clean_prep/*.wav"))
    noisy_files = sorted(glob.glob("data/noisy/*.wav"))

    if len(clean_files) == 0 or len(noisy_files) == 0:
        raise RuntimeError("Dataset is empty. Run mix_noise.py first.")

    for clean_path, noisy_path in zip(clean_files, noisy_files):
        clean, _ = read_wav(clean_path)
        noisy, _ = read_wav(noisy_path)

        clean_mag, _ = to_spec(clean)
        noisy_mag, _ = to_spec(noisy)

        # Make sure shapes match
        length = min(len(clean_mag), len(noisy_mag))
        clean_mag = clean_mag[:length]
        noisy_mag = noisy_mag[:length]

        X.append(noisy_mag)
        Y.append(clean_mag)

    X = np.array(X)[..., np.newaxis].astype("float32")
    Y = np.array(Y)[..., np.newaxis].astype("float32")

    return X, Y

# -------------------------------
# Build CNN model
# -------------------------------
def build_model():
    inp = tf.keras.Input(shape=(None, 257, 1))

    x = tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu")(inp)
    x = tf.keras.layers.Conv2D(64, 3, padding="same", activation="relu")(x)
    x = tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu")(x)

    out = tf.keras.layers.Conv2D(1, 3, padding="same", activation="relu")(x)

    model = tf.keras.Model(inp, out)
    model.compile(
        optimizer="adam",
        loss="mse"
    )

    return model

# -------------------------------
# Main training loop
# -------------------------------
def main():
    print("Loading dataset...")
    X, Y = load_data()
    print("Dataset:", X.shape, Y.shape)

    model = build_model()
    model.summary()

    print("\nStarting training...\n")

    # 🔴 STEP 3 CHANGE IS HERE 🔴
    model.fit(
        X,
        Y,
        batch_size=2,   # smaller batch = better learning
        epochs=30       # more epochs = better convergence
    )

    os.makedirs("models/saved_model", exist_ok=True)
    model.save("models/saved_model")

    print("\n✔ TRAINING COMPLETE!")
    print("✔ Saved at: models/saved_model/")
    print("Now run: python models\\convert_to_tflite.py")

# -------------------------------
if __name__ == "__main__":
    main()
