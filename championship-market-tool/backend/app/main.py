from fastapi import FastAPI

app = FastAPI(title="Championship Market Tool API")


@app.get("/health")
def health():
    return {"status": "ok"}
