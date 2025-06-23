import time
from collections import defaultdict, deque
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, requests_per_minute: int = 60):
        super().__init__(app)
        self.rpm   = requests_per_minute
        self._hits: dict[str, deque] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        ip  = request.client.host if request.client else "unknown"
        now = time.time()
        q   = self._hits[ip]
        while q and q[0] < now - 60:
            q.popleft()
        if len(q) >= self.rpm:
            return Response("Rate limit exceeded", status_code=429)
        q.append(now)
        return await call_next(request)
