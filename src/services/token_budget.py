from collections import defaultdict
import asyncio
import time


class CustomerBudget:

    def __init__(self):
        self.lock = asyncio.Lock()
        self.window = defaultdict(list)

    async def acquire(
        self,
        customer_id: str,
        estimated_tokens: int,
        budget: int,
    ):
        while True:

            async with self.lock:

                now = time.time()

                self.window[customer_id] = [
                    x
                    for x in self.window[customer_id]
                    if now - x[0] < 60
                ]

                used = sum(x[1] for x in self.window[customer_id])

                if used + estimated_tokens <= budget:
                    self.window[customer_id].append(
                        (
                            now,
                            estimated_tokens,
                        )
                    )
                    return

            await asyncio.sleep(2)


customer_budget = CustomerBudget()