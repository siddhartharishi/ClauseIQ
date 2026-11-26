from fastapi import FastAPI

app = FastAPI(title="ClauseIQ API", version="0.1.0")

@app.get("/health")
def health_check():
    return {"status": "ok"}
