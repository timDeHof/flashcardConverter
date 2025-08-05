import re
from typing import List, Tuple

class MarkdownValidator:
    @staticmethod
    def validate(content: str) -> Tuple[bool, List[str]]:
        errors = []
        
        # Check for card pattern
        card_pattern = r'### Card \d+\n\*\*Q: (.+?)\*\*\nA: (.+?)(?=\n### Card|\n---|\Z)'
        matches = re.findall(card_pattern, content, re.DOTALL)
        
        if not matches:
            errors.append("No valid flashcards found. Expected format: '### Card N' followed by '**Q: question**' and 'A: answer'")
        
        # Check for missing questions or answers
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('### Card'):
                card_num = line.split()[-1]
                
                # Check next line for question
                if i + 1 >= len(lines) or not lines[i + 1].startswith('**Q:'):
                    errors.append(f"Card {card_num}: Missing question format '**Q: ...**'")
                
                # Check for answer
                found_answer = False
                for j in range(i + 2, min(i + 10, len(lines))):
                    if lines[j].startswith('A:'):
                        found_answer = True
                        break
                    if lines[j].startswith('### Card'):
                        break
                
                if not found_answer:
                    errors.append(f"Card {card_num}: Missing answer starting with 'A:'")
        
        return len(errors) == 0, errors