import re
from typing import List, Dict
from .base import BaseParser

def extract_topics_from_headings(content: str) -> List[Dict[str, str]]:
    cards = []
    current_topic = "General"
    
    sections = re.split(r'\n(?=##\s)', content)
    
    for section in sections:
        heading_match = re.search(r'^##\s+(?:\d+\.\s+)?(.+)', section, re.MULTILINE)
        if heading_match:
            current_topic = heading_match.group(1).strip()
        
        card_pattern = r'### Card (\d+)\n\*\*Q: (.+?)\*\*\nA: (.+?)(?=\n### Card|\n---|\Z)'
        matches = re.findall(card_pattern, section, re.DOTALL)
        
        for card_num, question, answer in matches:
            topic_match = re.search(r'Topic:\s*(.+?)(?=\n|$)', answer, re.IGNORECASE)
            topic = topic_match.group(1).strip() if topic_match else current_topic
            
            if topic_match:
                answer = re.sub(r'Topic:\s*.+?(?=\n|$)', '', answer, flags=re.IGNORECASE).strip()
            
            cards.append({
                'number': int(card_num),
                'question': question.strip(),
                'answer': answer.strip(),
                'topic': topic
            })
    
    return sorted(cards, key=lambda x: x['number'])

class MarkdownParser(BaseParser):
    def parse(self, content: str) -> List[Dict[str, str]]:
        return extract_topics_from_headings(content)