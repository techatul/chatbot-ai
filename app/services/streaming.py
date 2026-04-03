from fastapi.responses import StreamingResponse

def stream_response(text):
    async def event_stream():
        for word in text.split():
            yield f"data: {word}\n\n"
    return StreamingResponse(event_stream(), media_type="text/event-stream")