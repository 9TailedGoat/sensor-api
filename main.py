from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Sensor API is running"}

@app.get("/health")
def read_root():
    return {"status": "ok"}