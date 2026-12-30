from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import shutil, os, subprocess, uuid

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok", "service": "danapi-demucs"}

@app.post("/separate")
async def separate(file: UploadFile = File(...)):
    uid = str(uuid.uuid4())[:8]
    os.makedirs(f"tmp/{uid}", exist_ok=True)
    inp = f"tmp/{uid}/input.mp3"
    with open(inp, "wb") as f:
        shutil.copyfileobj(file.file, f)
    subprocess.run(["python", "-m", "demucs", "-n", "htdemucs", "--out", f"tmp/{uid}/out", inp], check=True)
    out_dir = f"tmp/{uid}/out/htdemucs/input"
    files = os.listdir(out_dir)
    # return vocals if exists else first file
    target = "vocals.wav" if "vocals.wav" in files else files[0]
    return FileResponse(f"{out_dir}/{target}", filename=f"vocals_{uid}.wav")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=10000)
