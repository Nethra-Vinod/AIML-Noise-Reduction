import tensorflow as tf

converter = tf.lite.TFLiteConverter.from_saved_model("models/saved_model")
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite = converter.convert()

with open("models/model.tflite", "wb") as f:
    f.write(tflite)

print("model.tflite created!")
