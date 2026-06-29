# VERIFY.md

Fresh-clone verification – python-zstd-compression-classification-lab

## Commit verified

```
77d04e7c506585cf4c79be3ece1c7fb2e14aaaf2
python-zstd-compression-classification-lab – initial
```

## Fresh clone transcript

This lab **requires Python 3.14+** for `compression.zstd` (PEP 784). The transcript below uses `uv run --python 3.14` to provision/run CPython 3.14. uv was used **only for interpreter provisioning**, NOT for installing project dependencies.

```bash
$ git clone https://github.com/necat101/python-zstd-compression-classification-lab.git verify_zstd
Cloning into 'verify_zstd'...

$ cd verify_zstd

$ uv run --python 3.14 python -c "import sys; from compression import zstd; print(sys.version.split()[0], 'zstd OK')"
3.14.6 zstd OK

$ uv run --python 3.14 python -m py_compile generate_cases.py run_lab.py

$ uv run --python 3.14 python generate_cases.py
Wrote 48 cases to cases.json

$ uv run --python 3.14 python run_lab.py
Passed 768/768, failed 0
Wrote RESULTS.md, results_rows.csv (768 rows), results_rows.json
```

Exit code: 0

## Environment

- System Python: 3.12.3
- Benchmark Python: 3.14.6 (via `uv run --python 3.14`)
- Benchmark Python executable: `/home/ubuntu/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/bin/python3.14`
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- compression.zstd available: True
- zstd.ZstdCompressor available: True
- zstd.ZstdDict available: True
- unicodedata: 15.1.0
- Cases: 48 | Methods: 16 | Total runs: 768
- Network calls during benchmark: 0
- Subprocess count: 0
- uv used for interpreter provisioning: yes
- External ML / corpus / model / API calls: 0

## Artifacts produced

- `cases.json` – 48 deterministic synthetic compression-classification cases
- `RESULTS.md` – summary tables
- `results_rows.csv` – 768 rows, full per-method/per-case records
- `results_rows.json` – same data as JSON

All artifacts match the committed versions (modulo timestamps / tracemalloc memory counters in RESULTS.md).

## Interpreter provisioning note

`uv` was used to obtain/run CPython 3.14 (`uv run --python 3.14 …`). No pip, uv, or other package manager was used to install project dependencies (zstandard PyPI package, scikit-learn, numpy, pandas, etc.). The lab uses Python 3.14+ stdlib `compression.zstd` only. Network use occurred only during `uv python install 3.14` (one-time interpreter download, before the benchmark). No network calls occurred during `generate_cases.py` or `run_lab.py`.
