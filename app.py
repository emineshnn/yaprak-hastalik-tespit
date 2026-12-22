
from flask import Flask, render_template, request
import os
import json
import tensorflow as tf
import numpy as np
from werkzeug.utils import secure_filename
from PIL import Image

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
MODEL_PATH = "models/mobilenetv2_checkpoint"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Hastalık sınıflarını yükle
with open("models/siniflar.json", "r", encoding="utf-8") as dosya:
    siniflar = json.load(dosya)

# MobileNetV2 modelini oluştur
mobilenet = tf.keras.applications.MobileNetV2(
    weights=None,
    include_top=False,
    input_shape=(224, 224, 3)
)

mobilenet.trainable = False

model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(224, 224, 3)),
    tf.keras.layers.Rescaling(1./127.5, offset=-1),
    mobilenet,
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(38, activation="softmax")
])

# Model ağırlıklarını checkpoint dosyasından yükle
checkpoint = tf.train.Checkpoint(model=model)
durum = checkpoint.restore(MODEL_PATH)
durum.expect_partial()

# Dense katmanının ağırlıklarını yükle
dense_agirliklari = tf.train.load_variable(
    MODEL_PATH,
    "model/optimizer/_trainable_variables/0/.ATTRIBUTES/VARIABLE_VALUE"
)

dense_bias = tf.train.load_variable(
    MODEL_PATH,
    "model/optimizer/_trainable_variables/1/.ATTRIBUTES/VARIABLE_VALUE"
)

model.layers[-1].set_weights([dense_agirliklari, dense_bias])


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in {"png", "jpg", "jpeg"}
    )


def tahmin_yap(resim_yolu):
    resim = Image.open(resim_yolu).convert("RGB")
    resim = resim.resize((224, 224))

    resim = np.array(resim, dtype=np.float32)
    resim = np.expand_dims(resim, axis=0)

    tahminler = model.predict(resim, verbose=0)

    sinif_indeksi = int(np.argmax(tahminler[0]))
    guven = float(np.max(tahminler[0])) * 100

    return siniflar[sinif_indeksi], round(guven, 2)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/tahmin", methods=["POST"])
def tahmin():
    if "image" not in request.files:
        return "Fotoğraf seçilmedi."

    file = request.files["image"]

    if file.filename == "":
        return "Lütfen bir fotoğraf seçin."

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        dosya_yolu = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(dosya_yolu)

        hastalik, guven = tahmin_yap(dosya_yolu)

        return render_template(
            "result.html",
            image=filename,
            hastalik=hastalik,
            guven=guven
        )

    return "Lütfen JPG veya PNG formatında bir fotoğraf yükleyin."


if __name__ == "__main__":
    app.run(debug=True)
