from abc import ABC, abstractmethod
from typing import List
import time

class PatternMatcher(ABC):
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Returns the name of the algorithm."""
        pass

    @abstractmethod
    def search(self, pattern: str, text: str) -> List[int]:
        """
        Searches for the pattern in the text.
        Returns a list of starting indices where the pattern is found.
        """
        pass

    def timed_search(self, pattern: str, text: str):
        """Executes the search and measures the time taken."""
        start_time = time.perf_counter()
        results = self.search(pattern, text)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        return {
            "algorithm": self.name,
            "matches": len(results),
            "indices": results,
            "time_seconds": execution_time
        }