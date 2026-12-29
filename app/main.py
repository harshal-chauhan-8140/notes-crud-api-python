from fastapi import FastAPI

app = FastAPI(title="notes-crud-api")

@app.get("/health")
def health():
    return {
        "message": "server is healthy and running"
    }
