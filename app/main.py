from fastapi import FastAPI

app = FastAPI(title="Ai code reviewer")

@app.get("/health")
def health_check():
    return{"status": "ok"}


