from fastapi import FastAPI

app = FastAPI(
    title="Booking Meeting Room",
    description="API для бронирования переговорных комнат",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Booking Meeting Room API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}