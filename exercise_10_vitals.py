"""Process heart-rate readings concurrently with a bounded asyncio queue."""

import asyncio
import random


async def sensor(queue: asyncio.Queue[int | None]) -> None:
    while True:
        await asyncio.sleep(0.5)
        await queue.put(random.randint(40, 180))


async def monitor(queue: asyncio.Queue[int | None]) -> None:
    while True:
        reading = await queue.get()
        try:
            if reading is None:
                return
            if reading > 120:
                print(f"⚠️ ALERT: Heart rate at {reading}!")
            else:
                print(f"✅ Normal: {reading}")
        finally:
            queue.task_done()


async def main() -> None:
    queue: asyncio.Queue[int | None] = asyncio.Queue(maxsize=10)
    producer = asyncio.create_task(sensor(queue))
    consumer = asyncio.create_task(monitor(queue))
    try:
        await asyncio.sleep(10)
    finally:
        producer.cancel()
        await asyncio.gather(producer, return_exceptions=True)
        await queue.put(None)
        await queue.join()
        await consumer


if __name__ == "__main__":
    asyncio.run(main())
