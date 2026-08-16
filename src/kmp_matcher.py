from src.base_matcher import PatternMatcher
from typing import List

class KMPMatcher(PatternMatcher):
    
    @property
    def name(self) -> str:
        return "Knuth-Morris-Pratt (KMP)"

    def _compute_lps_array(self, pattern: str, m: int) -> List[int]:
        """
        Pre-processes the pattern to create the Longest Prefix Suffix (LPS) array.
        """
        lps = [0] * m
        length = 0  # length of the previous longest prefix suffix
        i = 1

        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                # Mismatch after some matches
                if length != 0:
                    # Fall back to the previous longest prefix suffix
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    def search(self, pattern: str, text: str) -> List[int]:
        n = len(text)
        m = len(pattern)
        indices = []

        if m == 0 or m > n:
            return indices

        # Step 1: Pre-process the pattern
        lps = self._compute_lps_array(pattern, m)
        
        # Step 2: Search the text
        i = 0  # index for text
        j = 0  # index for pattern
        
        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1

            if j == m:
                # Match found!
                indices.append(i - j)
                j = lps[j - 1]  # Reset j to find subsequent matches
                
            elif i < n and pattern[j] != text[i]:
                # Mismatch after j matches
                if j != 0:
                    j = lps[j - 1]  # Skip characters using LPS array
                else:
                    i += 1
                    
        return indices