import time
from fastapi import Request

REQUEST_COUNT = {}

async def logging_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    print(f"{request.url.path} took {time.time() - start:.2f}s")
    return response

async def rate_limit_middleware(request: Request, call_next):
    ip = request.client.host
    REQUEST_COUNT[ip] = REQUEST_COUNT.get(ip, 0) + 1

    if REQUEST_COUNT[ip] > 100:
        return JSONResponse({"error": "Rate limit exceeded"}, status_code=429)

    return await call_next(request)