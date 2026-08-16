from src.base_matcher import PatternMatcher
from typing import List

class NaiveMatcher(PatternMatcher):
    
    @property
    def name(self) -> str:
        return "Naive Pattern Matching"

    def search(self, pattern: str, text: str) -> List[int]:
        n = len(text)
        m = len(pattern)
        indices = []

        # If pattern is empty or longer than text, no matches are possible
        if m == 0 or m > n:
            return indices

        # Slide the pattern over text one by one
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break
            
            if match:
                indices.append(i)

        return indices