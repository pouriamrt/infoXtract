import asyncio
from config import Config
from infoXtract.extract_values import extract_values
from tqdm import tqdm
from pathlib import Path
import warnings
import logging

warnings.filterwarnings("ignore")
logging.getLogger().setLevel(logging.ERROR)

config = Config()
CONCURRENCY = 4

async def safe_extract(paper: Path, sem: asyncio.Semaphore):
    """Wrap extract_values with a semaphore, error handling, and cancellation awareness."""
    async with sem:
        try:
            return await extract_values(paper.name.replace(".pdf", ""))
        except asyncio.CancelledError:
            return None
        except Exception as e:
            print(f"\n❌ Error processing {paper.name}: {str(e)}")
            return None

async def main():
    papers = Path(config.paper_dir).glob("*.pdf")
    sem = asyncio.Semaphore(CONCURRENCY)

    tasks = [asyncio.create_task(safe_extract(p, sem)) for p in papers]

    try:
        with tqdm(total=len(tasks), desc="Processing PDFs") as pbar:
            for coro in asyncio.as_completed(tasks):
                try:
                    await coro
                finally:
                    pbar.update(1)

    except KeyboardInterrupt:
        for t in tasks:
            if not t.done():
                t.cancel()

        await asyncio.gather(*tasks, return_exceptions=True)
        print("\nCancelled by user (Ctrl+C). Clean exit.")


if __name__ == "__main__":
    asyncio.run(main())
    print("Done")
