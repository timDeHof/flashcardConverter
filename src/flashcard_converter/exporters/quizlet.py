from pathlib import Path
from typing import List, Dict

class QuizletExporter:
    @staticmethod
    def export(cards: List[Dict], output_file: str) -> Path:
        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            for card in cards:
                f.write(f"{card['question']}\t{card['answer']}\n")
        return output_path