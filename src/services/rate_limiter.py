import asyncio
import time
from collections import deque
from src.config import settings


class RateLimiter:
    def __init__(self):
        self.request_window = deque()
        self.token_window = deque()
        self.lock = asyncio.Lock()

    async def acquire(self, estimated_tokens: int):
        while True:
            async with self.lock:
                now = time.time()

                while self.request_window and now - self.request_window[0] > 60:
                    self.request_window.popleft()

                while self.token_window and now - self.token_window[0][0] > 60:
                    self.token_window.popleft()

                requests_used = len(self.request_window)
                tokens_used = sum(x[1] for x in self.token_window)

                if (
                    requests_used < settings.LLM_REQUESTS_PER_MINUTE
                    and tokens_used + estimated_tokens
                    <= settings.LLM_TOKENS_PER_MINUTE
                ):
                    self.request_window.append(now)
                    self.token_window.append((now, estimated_tokens))
                    return

            await asyncio.sleep(1)


rate_limiter = RateLimiter()