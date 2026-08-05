from fastapi import FastAPI, UploadFile, File
import uvicorn
from io import BytesIO
from PIL import Image
import numpy as np

app = FastAPI()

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

    return {
        "filename": file.filename,
        # Returns dimensions like (height, width, channels)
        "image_shape": image.shape
    }


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
