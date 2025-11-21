import asyncio
import aiofiles
import shutil
import logging
from pathlib import Path
import argparse

logging.basicConfig(filename="errors.log", level=logging.ERROR)

async def copy_file(file_path: Path, output_folder: Path):
    try:
        ext = file_path.suffix.replace(".", "")
        target_dir = output_folder / ext
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy(file_path, target_dir / file_path.name)
    except Exception as e:
        logging.error(f"Error copying {file_path}: {e}")

async def read_folder(source_folder: Path, output_folder: Path):
    tasks = []
    async for file in _iter_files(source_folder):
        tasks.append(asyncio.create_task(copy_file(file, output_folder)))
    await asyncio.gather(*tasks)

async def _iter_files(folder: Path):
    for path in folder.rglob("*"):
        if path.is_file():
            yield path

def main():
    parser = argparse.ArgumentParser(description="Async file sorter")
    parser.add_argument("source", help="Source folder")
    parser.add_argument("output", help="Output folder")
    args = parser.parse_args()

    source_folder = Path(args.source)
    output_folder = Path(args.output)

    asyncio.run(read_folder(source_folder, output_folder))

if __name__ == "__main__":
    main()

