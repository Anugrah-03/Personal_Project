from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import csv
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CSV_FILE = "events.csv"


@app.post("/events")
async def receive_event(request: Request):
    event = await request.json()

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["event", "url", "title", "timestamp"]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(event)

    return {"status": "received"}