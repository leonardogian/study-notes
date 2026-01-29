"""
Async Python - Concurrency and Parallelism
Study notes on asynchronous programming
"""

import asyncio
from typing import List, Any
from dataclasses import dataclass
import time


# ============================================================================
# BASIC ASYNC/AWAIT
# ============================================================================

async def fetch_data(url: str, delay: float = 1.0) -> dict:
    """Simulate fetching data from URL."""
    print(f"Fetching: {url}")
    await asyncio.sleep(delay)  # Simulate I/O
    return {"url": url, "status": 200, "data": "..."}


async def main_sequential():
    """Sequential execution - slow."""
    result1 = await fetch_data("https://api.example.com/users")
    result2 = await fetch_data("https://api.example.com/posts")
    result3 = await fetch_data("https://api.example.com/comments")
    return [result1, result2, result3]


async def main_concurrent():
    """Concurrent execution - fast."""
    tasks = [
        fetch_data("https://api.example.com/users"),
        fetch_data("https://api.example.com/posts"),
        fetch_data("https://api.example.com/comments"),
    ]
    results = await asyncio.gather(*tasks)
    return results


# ============================================================================
# ASYNCIO PATTERNS
# ============================================================================

async def fetch_with_timeout(url: str, timeout: float) -> dict:
    """Fetch with timeout handling."""
    try:
        result = await asyncio.wait_for(
            fetch_data(url, delay=2.0),
            timeout=timeout
        )
        return result
    except asyncio.TimeoutError:
        return {"url": url, "error": "Timeout"}


async def fetch_first_completed(urls: List[str]) -> dict:
    """Return first completed result."""
    tasks = [asyncio.create_task(fetch_data(url)) for url in urls]
    
    done, pending = await asyncio.wait(
        tasks,
        return_when=asyncio.FIRST_COMPLETED
    )
    
    # Cancel pending tasks
    for task in pending:
        task.cancel()
    
    # Return first result
    return done.pop().result()


# ============================================================================
# ASYNC CONTEXT MANAGERS
# ============================================================================

class AsyncDatabaseConnection:
    """Async context manager for database connections."""
    
    def __init__(self, host: str):
        self.host = host
        self.connection = None
    
    async def __aenter__(self):
        print(f"Connecting to {self.host}...")
        await asyncio.sleep(0.1)  # Simulate connection
        self.connection = {"host": self.host, "connected": True}
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"Disconnecting from {self.host}...")
        await asyncio.sleep(0.1)
        self.connection = None
        return False
    
    async def query(self, sql: str) -> List[dict]:
        print(f"Executing: {sql}")
        await asyncio.sleep(0.1)
        return [{"id": 1, "name": "Result"}]


async def use_database():
    async with AsyncDatabaseConnection("localhost") as db:
        results = await db.query("SELECT * FROM users")
        return results


# ============================================================================
# ASYNC GENERATORS
# ============================================================================

async def async_range(start: int, end: int, delay: float = 0.1):
    """Async generator example."""
    for i in range(start, end):
        await asyncio.sleep(delay)
        yield i


async def process_stream():
    """Process async stream."""
    async for num in async_range(0, 5):
        print(f"Received: {num}")


# ============================================================================
# SEMAPHORE FOR RATE LIMITING
# ============================================================================

async def limited_fetch(
    url: str, 
    semaphore: asyncio.Semaphore
) -> dict:
    """Fetch with rate limiting."""
    async with semaphore:
        print(f"Fetching (limited): {url}")
        return await fetch_data(url, delay=0.5)


async def fetch_with_rate_limit(urls: List[str], max_concurrent: int = 3):
    """Fetch multiple URLs with rate limiting."""
    semaphore = asyncio.Semaphore(max_concurrent)
    tasks = [limited_fetch(url, semaphore) for url in urls]
    return await asyncio.gather(*tasks)


# ============================================================================
# ASYNC QUEUE FOR PRODUCER/CONSUMER
# ============================================================================

async def producer(queue: asyncio.Queue, items: List[str]):
    """Producer coroutine."""
    for item in items:
        await asyncio.sleep(0.1)
        await queue.put(item)
        print(f"Produced: {item}")
    
    # Signal completion
    await queue.put(None)


async def consumer(queue: asyncio.Queue, name: str):
    """Consumer coroutine."""
    while True:
        item = await queue.get()
        if item is None:
            await queue.put(None)  # Propagate signal
            break
        print(f"{name} consumed: {item}")
        await asyncio.sleep(0.2)
        queue.task_done()


async def producer_consumer_example():
    """Producer/Consumer pattern."""
    queue: asyncio.Queue = asyncio.Queue(maxsize=5)
    
    items = ["item1", "item2", "item3", "item4", "item5"]
    
    await asyncio.gather(
        producer(queue, items),
        consumer(queue, "Consumer-1"),
        consumer(queue, "Consumer-2"),
    )


# ============================================================================
# TASK GROUPS (Python 3.11+)
# ============================================================================

async def task_group_example():
    """TaskGroup for structured concurrency."""
    results = []
    
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetch_data("url1", 0.5))
        task2 = tg.create_task(fetch_data("url2", 0.3))
        task3 = tg.create_task(fetch_data("url3", 0.4))
    
    # All tasks completed here
    results = [task1.result(), task2.result(), task3.result()]
    return results


# ============================================================================
# RUNNING ASYNC CODE
# ============================================================================

def sync_wrapper():
    """Run async code from sync context."""
    result = asyncio.run(main_concurrent())
    return result


if __name__ == "__main__":
    print("=== Sequential vs Concurrent ===")
    
    start = time.perf_counter()
    asyncio.run(main_sequential())
    print(f"Sequential: {time.perf_counter() - start:.2f}s")
    
    start = time.perf_counter()
    asyncio.run(main_concurrent())
    print(f"Concurrent: {time.perf_counter() - start:.2f}s")
    
    print("\n=== Async Database ===")
    asyncio.run(use_database())
    
    print("\n=== Rate Limited ===")
    urls = [f"https://api.example.com/{i}" for i in range(6)]
    asyncio.run(fetch_with_rate_limit(urls, max_concurrent=2))
