from fastapi import FastAPI, UploadFile, File
import uvicorn
from io import BytesIO
from PIL import Image
import numpy as np
import tensorflow as tf

app = FastAPI()

Model = tf.keras.models.load_model("../save_model/my_model.keras")
CLASS_NAMES = ["EARLY BIGHT", "LATE BLIGHT", "HEALTHY"]
# Run command reminder:
# fastapi dev main.py (or python main.py)


@app.get("/ping")
async def ping():
    return "Hello, I am alive!"


def read_imagefile(file_bytes: bytes) -> np.ndarray:
    image = Image.open(BytesIO(file_bytes))
    image_np = np.array(image)
    return image_np


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Read the file contents asynchronously
    image_bytes = await file.read()

    # Process the image using the helper function
    image = read_imagefile(image_bytes)
    # Resize to match model input
    image_batch = tf.image.resize(image, (256, 256))
    image_batch = np.expand_dims(image, axis=0)  # Add batch dimension

    # Make prediction
    predictions = Model.predict(image_batch)
    predicted_class = CLASS_NAMES[np.argmax(predictions[0])]

    return {
        "filename": file.filename,
        # Returns dimensions like (height, width, channels)
        "image_shape": image.shape,
        "predicted_class": predicted_class
    }


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
