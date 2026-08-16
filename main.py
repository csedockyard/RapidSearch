from src.naive_matcher import NaiveMatcher
from src.kmp_matcher import KMPMatcher
from src.rkarp_matcher import RabinKarpMatcher

def print_results(result: dict):
    print(f"--- {result['algorithm']} ---")
    print(f"Matches found at indices: {result['indices']}")
    print(f"Time taken: {result['time_seconds']:.6f} seconds\n")

if __name__ == "__main__":
    text = "ABABDABACDABABCABABABABDABACDABABCABAB"
    pattern = "ABABCABAB"
    
    print(f"Text length: {len(text)}")
    print(f"Pattern length: {len(pattern)}\n")
    
    # 1. Naive Matcher
    naive = NaiveMatcher()
    print_results(naive.timed_search(pattern, text))
    
    # 2. KMP Matcher
    kmp = KMPMatcher()
    print_results(kmp.timed_search(pattern, text))
    
    # 3. Rabin-Karp Matcher
    rk = RabinKarpMatcher()
    print_results(rk.timed_search(pattern, text))
    from src.trie_matcher import Trie

if __name__ == "__main__":
    print("--- Testing Trie Data Structure ---")
    trie = Trie()
    
    # Insert keywords into the Trie
    words = ["algorithm", "complexity", "computational", "geometry"]
    for word in words:
        trie.insert(word)
        print(f"Inserted: {word}")
        
    print("\n--- Search Results ---")
    print(f"Search 'algorithm': {trie.search('algorithm')}")
    print(f"Search 'algo': {trie.search('algo')} (Not an exact word)")
    print(f"Starts with 'algo': {trie.starts_with('algo')} (Is a valid prefix)")
    print(f"Search 'dynamic': {trie.search('dynamic')}")