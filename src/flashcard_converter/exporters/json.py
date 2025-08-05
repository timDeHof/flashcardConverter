import json
from pathlib import Path
from typing import List, Dict

class JSONExporter:
    @staticmethod
    def export(cards: List[Dict], output_file: str) -> Path:
        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(cards, f, indent=2, ensure_ascii=False)
        return output_path