from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from app.middleware.rate_limiter import RedirectRateLimitMiddleware
from app.services.url_shortener import get_long_url, get_or_create_short_url

app = FastAPI(
    title="function-demo",
    description="A demo FastAPI project.",
    version="0.1.0",
)

app.add_middleware(RedirectRateLimitMiddleware)


@app.get(
    "/",
    tags=["root"],
    summary="Root endpoint",
    description="Returns a simple greeting to confirm the API is reachable.",
)
def read_root():
    return {"message": "Hello, world!"}


@app.get(
    "/health",
    tags=["health"],
    summary="Health check",
    description="Returns the service status. Used for liveness/readiness checks.",
)
def health_check():
    return {"status": "ok"}


@app.get(
    "/function",
    tags=["demo"],
    summary="Function demo endpoint",
    description="Returns a sample greeting demonstrating a basic route.",
)
def function_demo():
    return {"message": "Hello, function!"}


class ShortenUrlRequest(BaseModel):
    url: str
    force_new: bool = True


class ShortenUrlResponse(BaseModel):
    short_url: str


@app.post(
    "/shorten",
    tags=["url"],
    summary="Shorten a URL",
    description=(
        "Accepts a well-formed URL and returns a shortened URL representing it. "
        "If force_new is true (the default) or no short URL exists yet for the given "
        "long URL, a new short URL is created; otherwise the existing short URL is returned."
    ),
    status_code=200,
)
def shorten_url(request: Request, payload: ShortenUrlRequest) -> ShortenUrlResponse:
    short_code = get_or_create_short_url(payload.url, payload.force_new)
    return ShortenUrlResponse(short_url=f"{request.base_url}{short_code}")


@app.get(
    "/{short_code}",
    tags=["url"],
    summary="Redirect to original URL",
    description="Looks up a shortened URL by its path code and redirects to the original long URL.",
    response_class=RedirectResponse,
    status_code=302,
)
def redirect(short_code: str):
    long_url = get_long_url(short_code)
    return RedirectResponse(url=long_url, status_code=302)