from fastapi import FastAPI

app = FastAPI(title="cicd-demo")


@app.get("/")
def root():
    return {"message": "Hello from the pipeline"}


@app.get("/health")
def health():
    return {"status": "ok"}
