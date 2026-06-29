# python-zstd-compression-classification-lab

A tiny, reproducible correctness lab for Python 3.14's stdlib `compression.zstd` module and compression-distance text-classification footguns. Compression can act as a crude similarity signal. Python 3.14's zstd stdlib support makes dependency-free experiments practical. Zstd dictionaries and incremental compression can be useful. BUT: compressed size is sensitive to document length, order, repeated boilerplate, window size, dictionary choice, compressor state, flush mode, Unicode normalization, byte encoding, label imbalance, and shared tokens. Safe claims distinguish toy local similarity demos from production ML, semantic understanding, authorship detection, or reliable classification.

## Hacker News thread access

The primary HN thread at https://news.ycombinator.com/item?id=46910624 ("Text classification with Python 3.14's ZSTD module", linking to https://maxhalford.github.io/blog/text-classification-zstd/) was read using the Hacker News CLI tool **before** writing this README. That thread is **sparse** – 1 comment (score 12), posted by the article author themselves, essentially saying "5 years ago I posted about text classification via data compression, now that Python 3.14 has shipped zstd in the stdlib, I revisited this approach – throughput figures are much better, you can do baseline machine learning with Python's standard library!"

Because the primary 2026 thread is so sparse, I also read the **related older HN discussion** at https://news.ycombinator.com/item?id=27440093 ("Text Classification by Data Compression", 2021, 41 comments), which the new post explicitly says it is revisiting. The sentiment summary below distinguishes primary-thread sentiment from older-related-thread sentiment, and does not pretend the small 2026 thread had a huge debate.

The sentiment summary reflects actual HN discussion themes from both threads, not just the article titles.

## What Hacker News users were actually debating

### Primary 2026 thread (id 46910624 – sparse)

Only 1 comment (by the article author Lemaxoxo): revisiting the 2021 compression-classification approach now that Python 3.14 ships zstd in the standard library, throughput is much better, "you can do baseline machine learning with Python's standard library!" – That's it. No debate, no counter-arguments, no discussion of caveats in the primary thread due to low engagement (score 12, 1 comment).

### Related older 2021 thread (id 27440093 – substantial, 41 comments)

This is where the actual debate happened:

- **Compression as classification – intellectually interesting.** Multiple commenters found the compression-as-similarity idea fascinating, connecting it to Kolmogorov complexity, normalized compression distance (Cilibrasi/Vitányi), and the theoretical result that "a perfect compressor that returns the shortest non-halting prefix-free Turing machine that outputs the dataset would essentially be the best classifier we could create" (Xcelerate). The Hutter Prize (compressing Wikipedia → AI research) was mentioned (timeinput). University of Waikato research using compression for named entity tagging was cited (jll29).
- **Practical caveats – compressor choice matters.** felixhandte: "Gzip is not a suitable compressor for this use case, because it's limited to a 32KB window. So the input can only be correlated with the last 32KB of the reference texts." Also: "You can save a great deal in computation by avoiding recompressing the reference texts over and over – some compression algorithms support checkpointing the compression state so that it can be resumed repeatedly (dictionary-based compression)."
- **Computational cost.** Multiple commenters noted the cost of compressing every test document against every class corpus. lovasoa: "You don't have to recompress the whole corpus to add a single document – all the compression algorithms mentioned here work in a streaming fashion. You could just save the internal state after compressing the training data, and then reuse that state." pxx: "Aren't the block sizes too small? gzip uses 64k block sizes and it seems like the compressed sizes are several times larger."
- **Compression ≠ semantic understanding.** autokad: "that's not unlike using an autoencoder to score a document as an anomaly amongst the other labels?" – framing it as anomaly detection / similarity, not semantic classification. Multiple commenters cautioned against confusing compression ratio with understanding.
- **Order sensitivity / byte-level patterns.** sean_pedersen asked whether concatenating the test document with the compressed class corpus would work (saving compute time) – highlighting that compression is sensitive to byte order and locality.
- **Real-world applications mentioned:** Using compression to detect redundancy/similarity in codebases for refactoring candidates (userbinator). Reading difficulty scoring – "The better it gzips, the easier it is to read" as part of an educational scoring metric (donatj). Finding mailing addresses in scraped web pages using LZW-type compression trained on known addresses (thomasluce). These were all presented as niche/heuristic uses, not production ML replacements.
- **"What about long documents / images?"** – Fragoel2 asked about applying this to images. totorovirus: "does this work for very long documents? i.e. entire book? And if this is the case, why are nlp researchers still struggling with increasing transformer width?" – highlighting that compression-based classification has different scaling properties than neural approaches, but is not a replacement.
- **Kolmogorov complexity / normalized compression distance** – woliveirajr pointed to the formal theoretical foundation (Cilibrasi/Vitányi, 2005), grounding the approach in information theory rather than presenting it as a novel ML trick.
- **Overall sentiment in 2021:** intellectually intriguing, theoretically well-grounded, practically limited by computational cost and the fact that compression ratio is a crude similarity signal, not semantic understanding. Useful for toy demos, niche heuristics, and teaching – not a production NLP replacement.

### Connecting the two threads

The 2026 post explicitly revisits the 2021 approach with Python 3.14's stdlib zstd support. The argument: zstd is faster and has better dictionary support than gzip, and now that it's in the Python standard library (PEP 784), you can run compression-based text classification experiments with zero external dependencies. Throughput is "much better" than 5 years ago. The claim is "baseline machine learning with Python's standard library" – framed as a fun/educational baseline, not a production system.

No HN commenters in the sparse 2026 thread pushed back on the approach – there simply wasn't enough discussion for a debate. The caveats (length bias, boilerplate sensitivity, order effects, compressor state, dictionary choice, semantic vs byte-level similarity) come from the richer 2021 thread and from general compression/ML knowledge.

## What this lab does

Tests 48 deterministic synthetic toy documents covering:
two-class / three-class classification, insufficient classes → unknown, repeated-token bias, boilerplate-ambiguous classification, short-document low-confidence, long-document length bias, length-normalized scoring, label-name leakage, shuffled word order, punctuation/newline formatting effects, casefolding, Unicode NFC/NFD normalization, emoji/non-ASCII encoding, UTF-8 replacement data loss, gzip/zlib/bz2/lzma baselines vs zstd, zstd one-shot, ZstdDict similarity, wrong dictionary hurting score, dictionary-too-small caveat, compressor state mutation, flush mode (CONTINUE/FLUSH_BLOCK/FLUSH_FRAME), A+B order asymmetry, compress(A+B) length sensitivity, semantic vs byte-level similarity caveat, shared boilerplate, class imbalance, tie/ambiguous, noisy tokens, stopword domination, random bytes / binary input rejection, zstd round-trip, corrupted zstd error handling, multi-frame caveat, zstd file API round-trip, text-mode encoding, compression level caveat, window truncation, external ML not tested, and naive-method failure cases (length bias, boilerplate bias, case sensitivity).

All labels and texts are fake: toy_space, toy_cooking, toy_music, toy_gardening, Example Rocket Note, Synthetic Salsa Recipe, Fictional Guitar Memo, Demo Seed Packet, Toy Orbit Bulletin.

16 methods (Python stdlib only, **Python 3.14+ required for `compression.zstd`**):
1. `preserve_original_text_bytes_baseline` – preserve original text bytes/labels before compression
2. `zstd_availability_guard` – verify Python 3.14 `compression.zstd` is available
3. `zstd_one_shot_size_baseline` – `compression.zstd.compress`, record size, no semantic claims
4. `zstd_dictionary_similarity_demo` – build tiny `ZstdDict` from class buffers, classify by smallest compressed output
5. `zstd_incremental_state_caveat_demo` – compressor state mutation must not contaminate independent trials
6. `zstd_flush_mode_caveat_demo` – CONTINUE / FLUSH_BLOCK / FLUSH_FRAME behavior caveats
7. `gzip_one_shot_baseline` – stdlib gzip.compress
8. `zlib_one_shot_baseline` – stdlib zlib.compress
9. `bz2_one_shot_baseline` – stdlib bz2.compress
10. `lzma_one_shot_baseline` – stdlib lzma.compress
11. `naive_token_overlap_baseline` – simple token-overlap baseline to check if zstd is mostly tracking repeated tokens
12. `length_normalized_score_demo` – raw compressed-size delta vs length-normalized score
13. `unicode_normalization_policy_demo` – NFC/NFD/casefold preprocessing before compression
14. `zstd_roundtrip_and_error_checker` – compress/decompress round-trip, corrupted-byte error handling
15. `zstd_file_api_roundtrip_demo` – `compression.zstd.open` / `ZstdFile`, binary/text-mode caveats
16. `external_ml_truth_not_tested_marker` – real ML accuracy / semantic understanding / authorship / fairness / production NLP NOT tested

## Scope / safety

**This is a toy local lab, NOT:**
- a production ML system
- a classifier for real people
- an authorship detector
- a moderation system
- a plagiarism detector
- an identity / sensitive-attribute inference tool
- a benchmark against real ML
- a data-mining tool

All documents are synthetic and fake. No 20-newsgroups, Common Crawl, Wikipedia, emails, forums, scraped pages, books, customer documents, logs, support tickets, product reviews, medical/legal/financial text, leaked datasets, or public corpora. Do not use this lab to infer a real document's author, topic, ideology, intent, quality, truth, or semantic meaning. Compression ratio is NOT semantic understanding.

## Running

**Requires Python 3.14+** (`compression.zstd` was added in Python 3.11? No – wait, `compression.zstd` is Python 3.14+, PEP 784. Yes, 3.14.)

If your system Python is older (e.g. 3.12), use `uv` to provision Python 3.14 – **uv is allowed ONLY for interpreter provisioning, NOT for installing project dependencies:**

```bash
# prove the interpreter
uv run --python 3.14 python -c "import sys; from compression import zstd; print(sys.version); print(zstd)"

# compile / run
uv run --python 3.14 python -m py_compile generate_cases.py run_lab.py
uv run --python 3.14 python generate_cases.py   # writes cases.json (48 cases)
uv run --python 3.14 python run_lab.py         # writes RESULTS.md + results_rows.csv/json
```

No pip install. No external ML/charset/corpus libraries (no scikit-learn, numpy, pandas, torch, transformers, nltk, spacy, zstandard PyPI package, etc.). Python 3.14+ stdlib only (`compression.zstd`, `zlib`, `gzip`, `bz2`, `lzma`, `json`, `pathlib`, `tempfile`, `csv`, `statistics`, `platform`, `time`, `random`, `textwrap`, `collections`, `unicodedata`, `tracemalloc`).

## Results (2026-06-29)

- Cases: 48 | Methods: 16 | Total runs: 768
- Passed: 768 | Failed: 0
- System Python: 3.12.3 | Benchmark Python: 3.14.6 (via `uv run --python 3.14`)
- Platform: Linux
- compression.zstd available: True | ZstdCompressor: True | ZstdDict: True
- 0 subprocesses, 0 network calls during benchmark, 0 external ML/corpus/API calls
- uv used only for Python 3.14 interpreter provisioning

See `RESULTS.md` for full tables and `results_rows.csv` for per-method/per-case records.

## License

MIT
