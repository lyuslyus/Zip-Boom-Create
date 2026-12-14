import argparse
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile

ABSOLUTE_MAX_TEST_FILE_SIZE_BYTES = 50 * 1024 * 1024
MAX_TEST_FILE_SIZE_BYTES = 10 * 1024 * 1024
CHUNK_SIZE = 64 * 1024


def create_test_archive(name: str, file_size: int) -> Path:
    if not name or Path(name).name != name or name in {".", ".."}:
        raise ValueError("name must be a filename stem, not a path")
    if file_size < 0:
        raise ValueError("file-size must be zero or greater")
    size_limit = min(MAX_TEST_FILE_SIZE_BYTES, ABSOLUTE_MAX_TEST_FILE_SIZE_BYTES)
    if file_size > size_limit:
        raise ValueError(
            f"file-size cannot exceed the configured limit ({size_limit} bytes)"
        )

    output_path = Path(f"{name}.zip")
    with ZipFile(output_path, "w", compression=ZIP_STORED) as archive:
        with archive.open("test-data.bin", "w", force_zip64=True) as test_file:
            remaining = file_size
            while remaining:
                chunk_size = min(CHUNK_SIZE, remaining)
                test_file.write(bytes(chunk_size))
                remaining -= chunk_size

    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a small, size-bounded ZIP archive for testing."
    )
    parser.add_argument(
        "--file-size",
        type=int,
        required=True,
        help=f"size of the test file in bytes (maximum {MAX_TEST_FILE_SIZE_BYTES})",
    )
    parser.add_argument(
        "--name",
        default="ZIP-TEST",
        help="output filename stem (default: ZIP-TEST)",
    )
    args = parser.parse_args()

    try:
        output_path = create_test_archive(args.name, args.file_size)
    except ValueError as error:
        parser.error(str(error))

    print(f"Created {output_path} with {args.file_size} bytes of test data.")


if __name__ == "__main__":
    main()
