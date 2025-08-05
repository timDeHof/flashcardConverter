import unittest
from pathlib import Path
from src.flashcard_converter import FlashcardConverter
from src.flashcard_converter.parsers.markdown import extract_topics_from_headings

class TestFlashcardConverter(unittest.TestCase):
    def setUp(self):
        self.test_file = Path("tests/fixtures/sample_flashcards.md")
    
    def test_parse_cards(self):
        if self.test_file.exists():
            converter = FlashcardConverter(str(self.test_file))
            self.assertGreater(len(converter.cards), 0)
    
    def test_topic_extraction(self):
        if self.test_file.exists():
            with open(self.test_file, 'r') as f:
                content = f.read()
            
            cards = extract_topics_from_headings(content)
            
            # Test heading-based topics
            card1 = next(c for c in cards if c['number'] == 1)
            self.assertEqual(card1['topic'], "Cloud Fundamentals")
            
            card10 = next(c for c in cards if c['number'] == 10)
            self.assertEqual(card10['topic'], "Global Infrastructure")
            
            # Test topic override
            card21 = next(c for c in cards if c['number'] == 21)
            self.assertEqual(card21['topic'], "Custom Topic")
            self.assertNotIn("Topic:", card21['answer'])
    
    def test_export_formats(self):
        if self.test_file.exists():
            converter = FlashcardConverter(str(self.test_file))
            
            csv_path = converter.to_csv("tests/output_test.csv")
            self.assertTrue(csv_path.exists())
            
            json_path = converter.to_json("tests/output_test.json")
            self.assertTrue(json_path.exists())

if __name__ == "__main__":
    unittest.main()