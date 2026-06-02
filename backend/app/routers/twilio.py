from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from fastapi.responses import Response
from app.config import Settings, get_settings
from app.database import SessionLocal
from app.services.twilio_stream import TwilioStreamService

router = APIRouter(prefix="/twilio", tags=["twilio"])


@router.post("/inbound-call")
def inbound_call(settings: Settings = Depends(get_settings)) -> Response:
    stream_url = f"{settings.websocket_public_url}/twilio/media-stream"
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Connect>
    <Stream url="{stream_url}" />
  </Connect>
</Response>"""
    return Response(content=twiml, media_type="application/xml")


@router.websocket("/media-stream")
async def media_stream(websocket: WebSocket) -> None:
    await websocket.accept()
    db = SessionLocal()
    service = TwilioStreamService(db, default_business_id=get_settings().default_business_id)
    try:
        while True:
            result = service.handle_message(await websocket.receive_text())
            await websocket.send_json(result)
    except WebSocketDisconnect:
        return
    finally:
        db.close()
