import tensorflow as tf
import numpy as np
from PIL import Image
import sys

img_height = 224
img_width = 224

model = tf.keras.models.load_model("hand_signal_model")

class_names = ['thumbs_down', 'thumbs_up']

def load_and_prep_image(img_path):
    img = Image.open(img_path).convert("RGB")
    img = img.resize((img_width, img_height))
    img_array = np.array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

if len(sys.argv) < 2:
    print("Usage: python src/predict_single.py path/to/image.jpg")
    sys.exit(1)

img_path = sys.argv[1]
img_array = load_and_prep_image(img_path)

predictions = model.predict(img_array)
score = tf.nn.softmax(predictions[0])

predicted_class = class_names[np.argmax(score)]
confidence = 100 * np.max(score)

print(f"Prediction: {predicted_class} ({confidence:.2f}% confidence)")
