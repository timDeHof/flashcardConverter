from abc import ABC, abstractmethod
from typing import List, Dict

class BaseParser(ABC):
    @abstractmethod
    def parse(self, content: str) -> List[Dict[str, str]]:
        """Parse content and return list of flashcards"""
        pass