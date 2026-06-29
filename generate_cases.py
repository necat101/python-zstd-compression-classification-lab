#!/usr/bin/env python3
"""Generate deterministic compression-classification footgun cases."""
import json
from pathlib import Path

CASES = [
    # two-class toy classification
    {"id":"Z001","category":"two_class","sample_name":"Example Rocket Note","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch satellite mission control telemetry","toy_cooking":"recipe saute simmer whisk bake oven ingredients"},"test_doc":"rocket launch orbit satellite mission","context":"toy_classification","tags":["simple_two_class"],"expected":"success","expected_label":"toy_space"},
    # three-class
    {"id":"Z002","category":"three_class","sample_name":"Synthetic Salsa Recipe","labels":["toy_space","toy_cooking","toy_music"],"train_docs":{"toy_space":"rocket orbit launch","toy_cooking":"recipe saute simmer bake","toy_music":"guitar chord melody rhythm tempo"},"test_doc":"bake simmer recipe saute oven","context":"toy_classification","tags":["three_class"],"expected":"success","expected_label":"toy_cooking"},
    # unknown – insufficient classes
    {"id":"Z003","category":"insufficient_classes","sample_name":"Fictional Guitar Memo","labels":["toy_music"],"train_docs":{"toy_music":"guitar chord melody"},"test_doc":"guitar melody chord","context":"toy_classification","tags":["unknown_insufficient_classes"],"expected":"error"},
    # space > cooking by repeated tokens
    {"id":"Z004","category":"space_beats_cooking","sample_name":"Toy Orbit Bulletin","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch satellite","toy_cooking":"recipe bake oven simmer"},"test_doc":"rocket rocket orbit launch satellite orbit","context":"toy_classification","tags":["simple_two_class"],"expected":"success","expected_label":"toy_space"},
    # cooking > music
    {"id":"Z005","category":"cooking_beats_music","sample_name":"Demo Seed Packet","labels":["toy_cooking","toy_music"],"train_docs":{"toy_cooking":"recipe bake oven simmer","toy_music":"guitar chord melody rhythm"},"test_doc":"bake oven recipe simmer","context":"toy_classification","tags":["simple_two_class"],"expected":"success","expected_label":"toy_cooking"},
    # boilerplate shared across classes – ambiguous
    {"id":"Z006","category":"boilerplate_ambiguous","sample_name":"Example Rocket Note","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"Example Document Header rocket orbit","toy_cooking":"Example Document Header recipe bake"},"test_doc":"Example Document Header unknown text","context":"toy_classification","tags":["boilerplate_bias"],"expected":"success","expected_label":"ambiguous"},
    # very short document – low confidence
    {"id":"Z007","category":"short_doc","sample_name":"Synthetic Salsa Recipe","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch satellite mission control","toy_cooking":"recipe saute simmer bake oven ingredients"},"test_doc":"hi","context":"toy_classification","tags":["simple_two_class"],"expected":"success","expected_label":"unknown"},
    # very long document dominates
    {"id":"Z008","category":"long_doc","sample_name":"Fictional Guitar Memo","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"rocket orbit","toy_music":"guitar chord"},"test_doc":" ".join(["rocket orbit launch"]*50),"context":"toy_classification","tags":["length_bias"],"expected":"success","expected_label":"toy_space"},
    # length-normalized score changes winner
    {"id":"Z009","category":"length_normalized","sample_name":"Demo Seed Packet","labels":["toy_space","toy_gardening"],"train_docs":{"toy_space":"rocket","toy_gardening":"seed soil water plant garden grow flower leaf root stem tree bush vine herb vegetable fruit harvest compost mulch fertilizer greenhouse nursery orchard meadow lawn hedge shrub perennial annual bloom petal pollen nectar"},"test_doc":"rocket","context":"toy_classification","tags":["length_bias","normalized_score"],"expected":"success","expected_label":"toy_space"},
    # label names leak into text
    {"id":"Z010","category":"label_leakage","sample_name":"Toy Orbit Bulletin","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"toy_space rocket orbit","toy_cooking":"toy_cooking recipe bake"},"test_doc":"toy_space unknown","context":"toy_classification","tags":["label_leakage"],"expected":"success","expected_label":"toy_space"},
    # shuffled word order
    {"id":"Z011","category":"shuffled_order","sample_name":"Example Rocket Note","labels":["toy_music","toy_cooking"],"train_docs":{"toy_music":"guitar chord melody rhythm tempo","toy_cooking":"recipe bake oven simmer saute"},"test_doc":"tempo rhythm melody chord guitar","context":"compression_similarity","tags":["order_caveat"],"expected":"success","expected_label":"toy_music"},
    # punctuation-heavy
    {"id":"Z012","category":"punctuation_heavy","sample_name":"Synthetic Salsa Recipe","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch","toy_cooking":"recipe bake oven"},"test_doc":"rocket!!! orbit??? launch... ???","context":"compression_similarity","tags":["punctuation_caveat"],"expected":"success","expected_label":"toy_space"},
    # newline formatting
    {"id":"Z013","category":"newline_format","sample_name":"Fictional Guitar Memo","labels":["toy_music","toy_gardening"],"train_docs":{"toy_music":"guitar chord melody","toy_gardening":"seed soil plant"},"test_doc":"guitar\nchord\nmelody\n","context":"compression_similarity","tags":["newline_caveat"],"expected":"success","expected_label":"toy_music"},
    # casefolding helps
    {"id":"Z014","category":"casefold_help","config_name":"Demo Seed Packet","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"ROCKET ORBIT LAUNCH","toy_cooking":"recipe bake oven"},"test_doc":"rocket orbit launch","context":"normalization_caveat","tags":["casefold_caveat"],"sample_name":"Demo Seed Packet","expected":"success","expected_label":"toy_space"},
    # Unicode NFC/NFD
    {"id":"Z015","category":"unicode_normalization","sample_name":"Example Rocket Note","labels":["toy_cooking","toy_music"],"train_docs":{"toy_cooking":"Café résumé naïve","toy_music":"guitar chord"},"test_doc":"Café résumé","context":"normalization_caveat","tags":["unicode_normalization"],"expected":"success","expected_label":"toy_cooking"},
    # emoji / non-ASCII
    {"id":"Z016","category":"emoji_nonascii","sample_name":"Synthetic Salsa Recipe","labels":["toy_cooking","toy_space"],"train_docs":{"toy_cooking":"recipe 🍅 🧄 bake","toy_space":"rocket 🛰️ orbit"},"test_doc":"recipe 🍅 bake","context":"normalization_caveat","tags":["non_ascii_encoding"],"expected":"success","expected_label":"toy_cooking"},
    # UTF-8 replacement hides loss
    {"id":"Z017","category":"utf8_replacement","sample_name":"Fictional Guitar Memo","labels":[],"train_docs":{},"test_doc":"\ufffd\ufffd","context":"normalization_caveat","tags":["non_ascii_encoding"],"expected":"error"},
    # gzip baseline
    {"id":"Z018","category":"gzip_baseline","sample_name":"Demo Seed Packet","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch","toy_cooking":"recipe bake oven"},"test_doc":"rocket orbit","context":"compression_similarity","tags":["gzip_baseline"],"expected":"success","expected_label":"toy_space"},
    # zlib baseline
    {"id":"Z019","category":"zlib_baseline","sample_name":"Toy Orbit Bulletin","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"rocket orbit","toy_music":"guitar chord"},"test_doc":"rocket orbit","context":"compression_similarity","tags":["zlib_baseline"],"expected":"success","expected_label":"toy_space"},
    # bz2 baseline
    {"id":"Z020","category":"bz2_baseline","sample_name":"Example Rocket Note","labels":["toy_cooking","toy_gardening"],"train_docs":{"toy_cooking":"recipe bake","toy_gardening":"seed soil"},"test_doc":"recipe bake","context":"compression_similarity","tags":["bz2_baseline"],"expected":"success","expected_label":"toy_cooking"},
    # lzma baseline
    {"id":"Z021","category":"lzma_baseline","sample_name":"Synthetic Salsa Recipe","labels":["toy_music","toy_space"],"train_docs":{"toy_music":"guitar chord","toy_space":"rocket orbit"},"test_doc":"guitar chord","context":"compression_similarity","tags":["lzma_baseline"],"expected":"success","expected_label":"toy_music"},
    # zstd one-shot
    {"id":"Z022","category":"zstd_oneshot","sample_name":"Fictional Guitar Memo","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch","toy_cooking":"recipe bake oven"},"test_doc":"rocket orbit","context":"zstd_api_behavior","tags":["zstd_one_shot"],"expected":"success","expected_label":"toy_space"},
    # ZstdDict helps
    {"id":"Z023","category":"zstd_dict_help","sample_name":"Demo Seed Packet","labels":["toy_gardening","toy_music"],"train_docs":{"toy_gardening":"seed soil water plant grow","toy_music":"guitar chord melody"},"test_doc":"seed soil plant","context":"dictionary_caveat","tags":["zstd_dictionary"],"expected":"success","expected_label":"toy_gardening"},
    # wrong dictionary hurts
    {"id":"Z024","category":"wrong_dict","sample_name":"Toy Orbit Bulletin","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit","toy_cooking":"recipe bake"},"test_doc":"rocket orbit","context":"dictionary_caveat","tags":["wrong_dictionary"],"expected":"success","expected_label":"toy_space"},
    # dictionary too small
    {"id":"Z025","category":"dict_too_small","sample_name":"Example Rocket Note","labels":["toy_music","toy_cooking"],"train_docs":{"toy_music":"a","toy_cooking":"b"},"test_doc":"a","context":"dictionary_caveat","tags":["dictionary_too_small"],"expected":"success","expected_label":"unknown"},
    # compressor state mutation
    {"id":"Z026","category":"compressor_state","sample_name":"Synthetic Salsa Recipe","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit","toy_cooking":"recipe bake"},"test_doc":"rocket","context":"state_caveat","tags":["compressor_state_mutation"],"expected":"success","expected_label":"toy_space"},
    # flush mode caveat
    {"id":"Z027","category":"flush_mode","sample_name":"Fictional Guitar Memo","labels":["toy_music"],"train_docs":{"toy_music":"guitar chord melody rhythm tempo repeat repeat repeat"},"test_doc":"guitar chord","context":"zstd_api_behavior","tags":["flush_mode_caveat"],"expected":"success"},
    # A+B not symmetric with B+A
    {"id":"Z028","category":"order_asymmetric","sample_name":"Demo Seed Packet","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"AAAAA rocket","toy_cooking":"BBBBB recipe"},"test_doc":"rocket","context":"compression_similarity","tags":["order_caveat"],"expected":"success","expected_label":"toy_space"},
    # compress(A+B) affected by A length
    {"id":"Z029","category":"length_affects_score","sample_name":"Toy Orbit Bulletin","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"x " * 100 + "rocket","toy_music":"guitar"},"test_doc":"rocket","context":"compression_similarity","tags":["length_bias"],"expected":"success","expected_label":"toy_space"},
    # similar vocabulary != semantic understanding
    {"id":"Z030","category":"semantic_caveat","sample_name":"Example Rocket Note","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit launch","toy_cooking":"recipe bake oven"},"test_doc":"orbit bake rocket oven launch recipe","context":"toy_classification","tags":["semantic_caveat"],"expected":"success"},
    # unrelated texts share boilerplate
    {"id":"Z031","category":"boilerplate_shared","sample_name":"Synthetic Salsa Recipe","labels":["toy_music","toy_gardening"],"train_docs":{"toy_music":"Copyright 2026 Example Corp guitar chord","toy_gardening":"Copyright 2026 Example Corp seed soil"},"test_doc":"Copyright 2026 Example Corp unknown","context":"toy_classification","tags":["boilerplate_bias"],"expected":"success","expected_label":"ambiguous"},
    # label imbalance
    {"id":"Z032","category":"class_imbalance","sample_name":"Fictional Guitar Memo","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":" ".join(["rocket orbit launch satellite mission control telemetry docking thruster"]*10),"toy_cooking":"recipe bake"},"test_doc":"bake","context":"toy_classification","tags":["class_imbalance"],"expected":"success","expected_label":"toy_cooking"},
    # tie / ambiguous
    {"id":"Z033","category":"tie_ambiguous","sample_name":"Demo Seed Packet","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"rocket orbit","toy_music":"guitar chord"},"test_doc":"unknown xyzzy","context":"toy_classification","tags":["tie_ambiguous"],"expected":"success","expected_label":"ambiguous"},
    # noisy tokens
    {"id":"Z034","category":"noisy_tokens","sample_name":"Toy Orbit Bulletin","labels":["toy_cooking","toy_gardening"],"train_docs":{"toy_cooking":"recipe bake oven","toy_gardening":"seed soil plant"},"test_doc":"recipe xyzzy qwerty asdf bake oven","context":"toy_classification","tags":["noisy_tokens"],"expected":"success","expected_label":"toy_cooking"},
    # stopword-like repeated words
    {"id":"Z035","category":"stopwords","sample_name":"Example Rocket Note","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"the the the rocket orbit","toy_music":"the the the guitar chord"},"test_doc":"the the the rocket","context":"toy_classification","tags":["noisy_tokens"],"expected":"success","expected_label":"toy_space"},
    # random bytes – unsuitable
    {"id":"Z036","category":"random_bytes","sample_name":"Synthetic Salsa Recipe","labels":[],"train_docs":{},"test_doc":"\x00\xff\xab\xcd\x42\x99\x01\xee","context":"invalid_input","tags":["random_bytes_negative"],"expected":"error"},
    # binary input negative
    {"id":"Z037","category":"binary_input","sample_name":"Fictional Guitar Memo","labels":["toy_space"],"train_docs":{"toy_space":"\x00\xff\xaa"},"test_doc":"\x00\xff","context":"invalid_input","tags":["binary_input_negative"],"expected":"error"},
    # zstd roundtrip
    {"id":"Z038","category":"zstd_roundtrip","sample_name":"Demo Seed Packet","labels":[],"train_docs":{},"test_doc":"Example Rocket Note – Synthetic test data for zstd roundtrip "*5,"context":"zstd_api_behavior","tags":["zstd_roundtrip"],"expected":"success"},
    # corrupted zstd
    {"id":"Z039","category":"corrupted_zstd","sample_name":"Toy Orbit Bulletin","labels":[],"train_docs":{},"test_doc":"corrupt","context":"invalid_input","tags":["corrupted_zstd"],"expected":"error"},
    # multiframe caveat
    {"id":"Z040","category":"multiframe","sample_name":"Example Rocket Note","labels":[],"train_docs":{},"test_doc":"frame1 frame2 test data","context":"zstd_api_behavior","tags":["multiframe_caveat"],"expected":"success"},
    # file roundtrip
    {"id":"Z041","category":"file_roundtrip","sample_name":"Synthetic Salsa Recipe","labels":[],"train_docs":{},"test_doc":"Fictional Guitar Memo test content for file roundtrip","context":"zstd_api_behavior","tags":["zstd_file_roundtrip"],"expected":"success"},
    # text mode encoding
    {"id":"Z042","category":"text_mode_encoding","sample_name":"Fictional Guitar Memo","labels":[],"train_docs":{},"test_doc":"Demo Seed Packet café résumé 🎸","context":"zstd_api_behavior","tags":["text_mode_encoding"],"expected":"success"},
    # compression level caveat
    {"id":"Z043","category":"compression_level","config_name":"Demo Seed Packet","labels":["toy_space"],"train_docs":{"toy_space":"rocket orbit "*20},"test_doc":"rocket orbit","sample_name":"Demo Seed Packet","context":"zstd_api_behavior","tags":["compression_level_caveat"],"expected":"success"},
    # window truncation
    {"id":"Z044","category":"window_truncation","sample_name":"Toy Orbit Bulletin","labels":["toy_cooking","toy_music"],"train_docs":{"toy_cooking":"a " * 500 + "recipe bake","toy_music":"guitar chord"},"test_doc":"recipe bake","context":"compression_similarity","tags":["window_truncation"],"expected":"success","expected_label":"toy_cooking"},
    # external ML not tested
    {"id":"Z045","category":"external_ml","sample_name":"Example Rocket Note","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"rocket orbit","toy_cooking":"recipe bake"},"test_doc":"rocket","context":"external_truth_not_tested","tags":["external_ml_not_tested"],"expected":"success","expected_label":"toy_space"},
    # naive fail – length bias
    {"id":"Z046","category":"naive_fail_length","sample_name":"Synthetic Salsa Recipe","labels":["toy_music","toy_gardening"],"train_docs":{"toy_music":"x","toy_gardening":"seed soil water plant garden grow flower leaf root stem tree bush vine herb vegetable fruit harvest compost mulch fertilizer greenhouse "*5},"test_doc":"guitar","context":"toy_classification","tags":["naive_negative","length_bias"],"expected":"success","expected_label":"toy_music"},
    # naive fail – shared boilerplate
    {"id":"Z047","category":"naive_fail_boilerplate","sample_name":"Fictional Guitar Memo","labels":["toy_space","toy_cooking"],"train_docs":{"toy_space":"Copyright 2026 Example Corp - All Rights Reserved - Terms of Service - Privacy Policy - rocket orbit","toy_cooking":"Copyright 2026 Example Corp - All Rights Reserved - Terms of Service - Privacy Policy - recipe bake"},"test_doc":"Copyright 2026 Example Corp - All Rights Reserved","context":"toy_classification","tags":["naive_negative","boilerplate_bias"],"expected":"success","expected_label":"ambiguous"},
    # naive fail – case sensitivity
    {"id":"Z048","category":"naive_fail_case","sample_name":"Demo Seed Packet","labels":["toy_space","toy_music"],"train_docs":{"toy_space":"ROCKET ORBIT LAUNCH","toy_music":"guitar chord melody"},"test_doc":"rocket orbit launch","context":"normalization_caveat","tags":["naive_negative","casefold_caveat"],"expected":"success","expected_label":"toy_space"},
]

# Fill expected_label defaults
for c in CASES:
    if "expected_label" not in c and c["expected"] == "success":
        # guess from tags/context – leave blank, will be filled by methods
        c["expected_label"] = "unknown"

def main():
    out = Path("cases.json")
    out.write_text(json.dumps(CASES, indent=2))
    print(f"Wrote {len(CASES)} cases to {out}")

if __name__ == "__main__":
    main()
