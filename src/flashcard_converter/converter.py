from pathlib import Path
from typing import List, Dict
from .parsers import MarkdownParser
from .exporters import CSVExporter, AnkiExporter, QuizletExporter, JSONExporter
from .validator import MarkdownValidator

class FlashcardConverter:
    def __init__(self, input_file: str):
        self.input_file = Path(input_file)
        self.cards = []
        self._parse_file()
    
    def _parse_file(self):
        with open(self.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        parser = MarkdownParser()
        self.cards = parser.parse(content)
        print(f"Parsed {len(self.cards)} flashcards from {self.input_file}")
    
    def to_csv(self, output_file: str = "output/flashcards.csv") -> Path:
        return CSVExporter.export(self.cards, output_file)
    
    def to_anki_txt(self, output_file: str = "output/flashcards_anki.txt") -> Path:
        return AnkiExporter.export(self.cards, output_file)
    
    def to_quizlet_txt(self, output_file: str = "output/flashcards_quizlet.txt") -> Path:
        return QuizletExporter.export(self.cards, output_file)
    
    def to_json(self, output_file: str = "output/flashcards.json") -> Path:
        return JSONExporter.export(self.cards, output_file)
    
    def create_study_sets_by_topic(self, output_dir: str = "output/topics") -> Path:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        topics = {}
        for card in self.cards:
            topic = card['topic']
            topics.setdefault(topic, []).append(card)
        
        for topic, topic_cards in topics.items():
            filename = f"{topic.lower().replace(' ', '_')}_flashcards.csv"
            CSVExporter.export(topic_cards, output_path / filename)
        
        return output_path

    def print_stats(self):
        topics = {}
        for card in self.cards:
            topics[card['topic']] = topics.get(card['topic'], 0) + 1
        
        print(f"Total cards: {len(self.cards)}")
        for topic, count in sorted(topics.items()):
            print(f"  {topic}: {count} cards")
        
        avg_length = sum(len(card['answer']) for card in self.cards) / len(self.cards)
        print(f"Average answer length: {avg_length:.0f} characters")
    
    def validate_format(self) -> bool:
        """Check if markdown format is correct"""
        with open(self.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        is_valid, errors = MarkdownValidator.validate(content)
        
        if is_valid:
            print("✅ Markdown format is correct")
        else:
            print("❌ Markdown format errors:")
            for error in errors:
                print(f"  - {error}")
        
        return is_valid
