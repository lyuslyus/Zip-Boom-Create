# Zip-Boom-Create

Creates a small, size-bounded ZIP archive for testing ZIP handling.

Requires Python 3.13.15. No third-party packages are needed.

```sh
python ZIPBOOM.py --file-size 1048576 --name sample
```

This creates `sample.zip` containing a single uncompressed `test-data.bin`
file of the requested size in bytes. The configurable
`MAX_TEST_FILE_SIZE_BYTES` limit in `ZIPBOOM.py` defaults to 10 MiB and cannot
exceed the built-in 50 MiB safety ceiling. The script does not create nested
archives or compression-amplified files.
