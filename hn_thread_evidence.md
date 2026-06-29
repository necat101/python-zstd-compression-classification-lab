# HN Thread Access Evidence

HN threads read via the Hacker News CLI tool (`hackernews get-item`) **before** writing README.md.

## Primary thread (sparse)

- **ID:** 46910624
- **Title:** "Text classification with Python 3.14's ZSTD module"
- **URL:** https://news.ycombinator.com/item?id=46910624
- **Linked article:** https://maxhalford.github.io/blog/text-classification-zstd/
- **Score:** 12 | **Comments:** 1
- **Posted:** 2026 (timestamp 1770368768)

The primary thread is **sparse** – 1 comment, by the article author (Lemaxoxo), essentially saying: "5 years ago I posted about text classification via data compression. Now that Python have shipped zstd in 3.14, I thought it would be time to revisit this approach. The throughput figures are much better. This means you can do baseline machine learning with Python's standard library!"

No debate, no counter-arguments in the primary thread due to low engagement.

## Related older thread (substantial – supporting context)

- **ID:** 27440093
- **Title:** "Text Classification by Data Compression"
- **URL:** https://news.ycombinator.com/item?id=27440093
- **Linked article:** https://maxhalford.github.io/blog/text-classification-by-compression/
- **Score:** 105 | **Comments:** 41
- **Posted:** 2021-06-14

This is where the actual debate happened. Key themes: compression-as-similarity / Kolmogorov complexity / normalized compression distance, gzip window size limits (32KB), compressor state checkpointing / dictionary-based compression, computational cost, Hutter Prize (compressing Wikipedia → AI), "perfect compressor = best classifier" theory, order sensitivity / byte-level patterns, using compression for code refactoring / reading difficulty / address finding heuristics, long documents / images, Kolmogorov complexity / Cilibrasi/Vitányi NCD.

The new 2026 post explicitly says it is revisiting the 2021 compression-classification idea now that Python 3.14 has zstd in the standard library.

## Access method

```bash
python3 ./hackernews get-item --id 46910624  # primary 2026 thread – 1 comment
python3 ./hackernews get-item --id 46910625  # the single comment
python3 ./hackernews get-item --id 27440093  # older 2021 thread – 41 comments
# ... then ~20 top comments from the 2021 thread individually:
# 27444692 (felixhandte – gzip window, compressor state checkpointing)
# 27442433 (jll29 – Waikato compression for NER, compression/understanding parallel)
# 27441474 (lovasoa – streaming compression, save/restore state)
# 27443885 (woliveirajr – Kolmogorov complexity, NCD, Cilibrasi/Vitányi)
# 27443315 (userbinator – compression for code refactoring)
# 27442689 (autokad – autoencoder anomaly scoring analogy)
# 27443016 (timeinput – Hutter Prize)
# 27443507 (Xcelerate – perfect compressor = best classifier theory)
# 27443324 (donatj – gzip for reading difficulty scoring)
# 27443103 (euske – LeCun / DjVu image compression)
# 27446225 (nightcracker – Information Theoretic Data Mining course)
# ... and more
```

Raw API responses saved in this repo:
- `hn_threads_raw.json` – story metadata for both threads (46910624, 46910625, 27440093)
- `hn_zstd_comments.jsonl` – ~20 comment bodies from the 2021 thread

The README.md sentiment summary was written from these actual HN comments, distinguishes primary-thread sentiment (sparse, 2026) from older-related-thread sentiment (substantial, 2021), and does not pretend the small 2026 thread had a huge debate.

## Date accessed

2026-06-29, before initial README.md commit.
