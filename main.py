"""Generate synthetic datasets and save them as Parquet files."""

import sys
import time
from pathlib import Path

from src.config import config
from src.data_generator import SyntheticDataGenerator


def main() -> int:
    """Generate customers, products, and orders under ``data/raw``."""
    started_at = time.perf_counter()
    output_dir = Path("data") / "raw"

    try:
        output_dir.mkdir(parents=True, exist_ok=True)

        generator = SyntheticDataGenerator(config)
        generation_started_at = time.perf_counter()
        datasets = {
            "customers": generator.generate_customers(),
            "products": generator.generate_products(),
            "orders": generator.generate_orders(),
        }
        generation_seconds = time.perf_counter() - generation_started_at

        file_sizes = {}
        for name, dataframe in datasets.items():
            file_path = output_dir / f"{name}.parquet"
            dataframe.to_parquet(file_path, index=False)
            file_sizes[file_path.name] = file_path.stat().st_size

        print(f"Generated datasets in {generation_seconds:.2f} seconds.")
        print(f"Saved Parquet files to {output_dir}:")
        for filename, size_bytes in file_sizes.items():
            print(f"  {filename}: {size_bytes:,} bytes ({size_bytes / 1024:.2f} KB)")
        print(f"Total elapsed time: {time.perf_counter() - started_at:.2f} seconds")
        return 0

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Data generation or file saving failed: {error}", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Unexpected error during data generation: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
