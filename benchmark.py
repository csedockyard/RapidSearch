from src.naive_matcher import NaiveMatcher
from src.kmp_matcher import KMPMatcher
from src.rkarp_matcher import RabinKarpMatcher

def run_benchmark():
    print("Generating massive worst-case dataset...")
    # Generate 5 million 'A's and one 'B'
    text = "A" * 5_000_000 + "B"
    # Generate 5 thousand 'A's and one 'B'
    pattern = "A" * 5_000 + "B"

    print(f"Text length: {len(text):,} characters")
    print(f"Pattern length: {len(pattern):,} characters")
    print("-" * 40)
    print("Running benchmark...\n")

    matchers = [
        KMPMatcher(),
        RabinKarpMatcher(),
        NaiveMatcher()  # Running Naive last because it will take the longest
    ]

    for matcher in matchers:
        print(f"Testing {matcher.name}...")
        result = matcher.timed_search(pattern, text)
        print(f" -> Matches found: {result['matches']}")
        print(f" -> Time taken: {result['time_seconds']:.4f} seconds")
        print("-" * 40)

if __name__ == "__main__":
    run_benchmark()