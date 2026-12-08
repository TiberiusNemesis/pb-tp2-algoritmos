"""Simulate concurrent downloads and isolate individual failures."""

import asyncio
import random
import time


async def download_file(filename: str) -> str:
    """Simulate one download, rejecting the explicitly unsafe filename."""
    print(f"Starting: {filename}")
    if filename == "virus.exe":
        raise ValueError(f"Rejected unsafe file: {filename}")
    await asyncio.sleep(random.uniform(1, 5))
    print(f"Finished: {filename}")
    return filename


async def main() -> None:
    filenames = ["report.pdf", "photo.jpg", "music.mp3", "video.mp4",
                 "notes.txt", "virus.exe"]
    start = time.perf_counter()
    results = await asyncio.gather(
        *(download_file(name) for name in filenames), return_exceptions=True
    )
    downloaded = []
    for result in results:
        if isinstance(result, BaseException):
            print(f"Download failed: {result}")
        else:
            downloaded.append(result)
    print(f"Downloaded files: {downloaded}")
    print(f"Elapsed time: {time.perf_counter() - start:.3f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
