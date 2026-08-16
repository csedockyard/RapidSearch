A benchmarking engine built to demonstrate the immense performance differences between various exact string matching algorithms when scaled to process massive datasets (like large text files or DNA sequences).

Algorithms Implemented
Naive Pattern Matching: The baseline brute-force approach. Useful for validation but suffers from O(N * M) time complexity.

Knuth-Morris-Pratt (KMP): An optimized algorithm utilizing a Longest Prefix Suffix (LPS) array to avoid redundant character evaluations, dropping time complexity to O(N + M).

Rabin-Karp: A mathematical approach utilizing rolling hashes to search for patterns, highly effective for multi-pattern searching.

Trie (Prefix Tree) Data Structure: A highly efficient tree structure built for instantaneous O(L) prefix and exact-word lookups across massive dictionaries.

Key Learnings & Benchmarks
The benchmarking module (benchmark.py) specifically tests the worst-case scenario for the Naive algorithm (overlapping repeating characters). It empirically proves the mathematical theory: KMP and Rabin-Karp bypass the overlap entirely and process millions of characters in fractions of a second, while the Naive algorithm hangs.

To run the search engines:
# Run the exact matching algorithms and Trie tests
python main.py

# Run the massive scale worst-case benchmark
python benchmark.py