from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from router import sensor, device

app = FastAPI(title="Smart Parking API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# add router
app.include_router(sensor.router)
app.include_router(device.router)

@app.get("/")
def root():
    return {"message": "Smart Parking Backend Running"}