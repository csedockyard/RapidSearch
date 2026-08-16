from src.base_matcher import PatternMatcher
from typing import List

class RabinKarpMatcher(PatternMatcher):
    
    def __init__(self, base: int = 256, prime: int = 101):
        # base is typically the alphabet size (256 for ASCII)
        # prime is used for the modulo arithmetic to avoid integer overflow
        self.d = base
        self.q = prime

    @property
    def name(self) -> str:
        return "Rabin-Karp"

    def search(self, pattern: str, text: str) -> List[int]:
        n = len(text)
        m = len(pattern)
        indices = []

        if m == 0 or m > n:
            return indices

        p_hash = 0  # Hash value for pattern
        t_hash = 0  # Hash value for text
        h = 1

        # The value of h would be "pow(d, m-1) % q"
        for i in range(m - 1):
            h = (h * self.d) % self.q

        # Calculate the initial hash value of pattern and first window of text
        for i in range(m):
            p_hash = (self.d * p_hash + ord(pattern[i])) % self.q
            t_hash = (self.d * t_hash + ord(text[i])) % self.q

        # Slide the pattern over text one by one
        for i in range(n - m + 1):
            # Check if the current hash values match
            if p_hash == t_hash:
                # If hashes match, verify character by character (to handle collisions)
                match = True
                for j in range(m):
                    if text[i + j] != pattern[j]:
                        match = False
                        break
                if match:
                    indices.append(i)

            # Calculate hash value for the next window of text
            if i < n - m:
                t_hash = (self.d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % self.q
                
                # We might get a negative value, convert it to positive
                if t_hash < 0:
                    t_hash = t_hash + self.q

        return indices