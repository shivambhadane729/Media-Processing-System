from fastapi import FastAPI, Request
import base64
import json

app = FastAPI()

@app.post("/")
async def receive_message(request: Request):
    body = await request.json()

    message = body.get("message", {})
    data = message.get("data")

    if data:
        decoded_data = base64.b64decode(data).decode("utf-8")
        event = json.loads(decoded_data)

        file_name = event.get("name")
        bucket_name = event.get("bucket")

        print(f"Received file: {file_name} from bucket: {bucket_name}")

    return {"status": "ok"}