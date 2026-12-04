from fastapi import FastAPI

app = FastAPI(
    title="Eagle's Wings Empowerment API",
    description="Backend API for donations, volunteers, contact and admin",
    version="0.1.0",
     )

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "API is running"}
