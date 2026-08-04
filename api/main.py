from fastapi import FastAPI, UploadFile, File
import uvicorn
from uvicorn import run

app = FastAPI()

#   fastapi --reload --host localhost --port 8000


@app.get("/ping")
async def ping():
    return "Hello, I am alive!"


# mport File¶
# Import File and UploadFile from fastapi:

@app.post("/predict")
async def predict(file: UploadFile):
    return {"filename": file.filename}
# http://localhost:8000/docs


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
