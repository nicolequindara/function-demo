from collections import defaultdict, deque
from time import monotonic

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

_WINDOW_SECONDS = 30
_MAX_REQUESTS = 3

# Literal GET routes that are not the redirect endpoint and should not be throttled.
_EXCLUDED_GET_PATHS = {"/", "/health", "/function", "/docs", "/redoc", "/openapi.json"}

_request_log: dict[str, deque] = defaultdict(deque)


class RedirectRateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        if request.method == "GET" and request.url.path not in _EXCLUDED_GET_PATHS:
            short_code = request.url.path
            timestamps = _request_log[short_code]
            now = monotonic()

            while timestamps and now - timestamps[0] > _WINDOW_SECONDS:
                timestamps.popleft()

            print(f"Rate limiting {short_code}: {len(timestamps)}")

            if len(timestamps) >= _MAX_REQUESTS:
                return JSONResponse(
                    status_code=409,
                    content={"detail": "Too many redirect requests. Please try again later."},
                )

            timestamps.append(now)

        return await call_next(request)
