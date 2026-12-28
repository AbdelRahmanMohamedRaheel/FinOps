from fastapi import FastAPI

app=FastAPI(title='FinOps')

@app.get("/health")
def health():
    return {"status":"ok"}