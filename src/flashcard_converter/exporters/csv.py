import csv
from pathlib import Path
from typing import List, Dict

class CSVExporter:
    @staticmethod
    def export(cards: List[Dict], output_file: str) -> Path:
        output_path = Path(output_file)
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Question', 'Answer', 'Topic'])
            for card in cards:
                writer.writerow([card['question'], card['answer'], card['topic']])
        return output_path