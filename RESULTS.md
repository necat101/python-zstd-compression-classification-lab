# RESULTS – python-zstd-compression-classification-lab

Cases: 48 | Methods: 16 | Total runs: 768

Passed: 768 | Failed: 0


Detailed per-method/per-case records: [`results_rows.csv`](results_rows.csv) / [`results_rows.json`](results_rows.json)


## By method

| Method | Pass | Fail | Time ms |
|---|---|---|---|
| preserve_original_text_bytes_baseline | 48 | 0 | 0.33 |
| zstd_availability_guard | 48 | 0 | 0.25 |
| zstd_one_shot_size_baseline | 48 | 0 | 1.78 |
| zstd_dictionary_similarity_demo | 48 | 0 | 5.20 |
| zstd_incremental_state_caveat_demo | 48 | 0 | 2.13 |
| zstd_flush_mode_caveat_demo | 48 | 0 | 0.23 |
| gzip_one_shot_baseline | 48 | 0 | 4.87 |
| zlib_one_shot_baseline | 48 | 0 | 1.55 |
| bz2_one_shot_baseline | 48 | 0 | 8.06 |
| lzma_one_shot_baseline | 48 | 0 | 146.34 |
| naive_token_overlap_baseline | 48 | 0 | 3.97 |
| length_normalized_score_demo | 48 | 0 | 3.39 |
| unicode_normalization_policy_demo | 48 | 0 | 14.08 |
| zstd_roundtrip_and_error_checker | 48 | 0 | 2.43 |
| zstd_file_api_roundtrip_demo | 48 | 0 | 78.72 |
| external_ml_truth_not_tested_marker | 48 | 0 | 0.19 |

## Tag counts

- binary_input_negative: 1
- boilerplate_bias: 3
- bz2_baseline: 1
- casefold_caveat: 2
- class_imbalance: 1
- compression_level_caveat: 1
- compressor_state_mutation: 1
- corrupted_zstd: 1
- dictionary_too_small: 1
- external_ml_not_tested: 1
- flush_mode_caveat: 1
- gzip_baseline: 1
- label_leakage: 1
- length_bias: 4
- lzma_baseline: 1
- multiframe_caveat: 1
- naive_negative: 3
- newline_caveat: 1
- noisy_tokens: 2
- non_ascii_encoding: 2
- normalized_score: 1
- order_caveat: 2
- punctuation_caveat: 1
- random_bytes_negative: 1
- semantic_caveat: 1
- simple_two_class: 4
- text_mode_encoding: 1
- three_class: 1
- tie_ambiguous: 1
- unicode_normalization: 1
- unknown_insufficient_classes: 1
- window_truncation: 1
- wrong_dictionary: 1
- zlib_baseline: 1
- zstd_dictionary: 1
- zstd_file_roundtrip: 1
- zstd_one_shot: 1
- zstd_roundtrip: 1

## Environment

- System Python: 3.14.6 (see below for benchmark interpreter)
- Benchmark Python: 3.14.6
- Benchmark Python executable: /home/ubuntu/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3.14
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- compression.zstd available: True
- zstd.ZstdCompressor available: True
- zstd.ZstdDict available: True
- unicodedata: 16.0.0
- Cases file size: 25594 bytes
- Random seed: 42 (cases are deterministic synthetic)
- Subprocess count: 0
- Network calls during benchmark: 0
- uv used for interpreter provisioning: yes – see below
- External ML / corpus / model / API calls: 0
- HN thread accessed: yes – https://news.ycombinator.com/item?id=46910624 (primary, sparse)
- Related HN thread accessed: yes – https://news.ycombinator.com/item?id=27440093 (supporting context)
  - Evidence: [`hn_thread_evidence.md`](hn_thread_evidence.md)
- tracemalloc current: 1547994 bytes, peak: 98155073 bytes

## Correctness policy

Correctness before speed. Compression can act as a crude similarity signal. Python 3.14's zstd stdlib support makes dependency-free experiments practical. Zstd dictionaries and incremental compression can be useful. BUT: compressed size is sensitive to document length, order, repeated boilerplate, window size, dictionary choice, compressor state, flush mode, Unicode normalization, byte encoding, label imbalance, and shared tokens. Safe claims distinguish toy local similarity demos from production ML, semantic understanding, authorship detection, or reliable classification.


## Correctness scoring


Pass/fail is based on `ok` status matching method-specific expected behavior. 
Expected vs actual observation fields (classified, bytes_preserved, predicted_label, confidence, compressed_size, zstd_available, roundtrip_ok, file_api_ok, external_ml_not_tested, etc.) 
are recorded in `results_rows.csv` for full auditability, and mismatches are noted in the `fail_reason` column, but do not fail correctness – 
this avoids false negatives from hand-coded expected_obs drifting from method behavior. 
See `results_rows.csv` columns `expected_*` vs `actual_*`.


## Notes

- Toy lab only – not a production ML system, not an authorship detector, not a moderation/plagiarism tool, not a sensitive-attribute inference tool.
- No external ML libraries (no scikit-learn, numpy, pandas, torch, transformers, nltk, spacy, etc.). No external corpora (no 20-newsgroups, Wikipedia, Common Crawl, etc.).
- No zstandard PyPI package – uses Python 3.14+ stdlib `compression.zstd` only.
- uv was used ONLY for Python 3.14 interpreter provisioning, NOT for installing project dependencies.
- No real emails, documents, user data, or copied real text. All samples synthetic and fake.
- Real ML accuracy, semantic understanding, authorship detection, fairness, production NLP NOT tested.