# Usage Guide

## Command Line Usage

```bash
# Convert any markdown file (all formats by default)
python main.py "path/to/your/flashcards.md"

# Use files from anywhere
python main.py "/Users/you/Documents/study.md"
python main.py "~/flashcards/aws-cards.md"
python main.py "../other-project/cards.md"

# Custom output directory
python main.py "cards.md" -o "my-exports"
python main.py "study.md" -o "/Users/you/Desktop/flashcard-exports"
python main.py "cards.md" -o "~/Downloads/study-materials"

# Specific formats with custom output
python main.py "aws.md" -o "aws-exports" --csv --anki
python main.py "study.md" -o "quizlet-ready" --quizlet --topics

# Validate any file
python main.py "/path/to/cards.md" --validate
```

## Command Line Options

- `input_file`: Path to any markdown file (required)
- `-o, --output-dir`: Custom output directory (default: "output")
- `--csv`: Export to CSV format
- `--anki`: Export to Anki text format
- `--quizlet`: Export to Quizlet format
- `--json`: Export to JSON format
- `--topics`: Create topic-based study sets
- `--all`: Export to all formats (default behavior)
- `--validate`: Only validate markdown format

## Python API

```python
from src.flashcard_converter import FlashcardConverter

# Use any markdown file
converter = FlashcardConverter("/path/to/your/cards.md")

# Export with custom paths
converter.to_csv("custom/output/cards.csv")
converter.to_anki_txt("exports/anki-cards.txt")
converter.print_stats()
```

## Input Format

```markdown
## Topic Name

### Card 1
**Q: Your question here?**
A: Your answer here.

### Card 2
**Q: Another question?**
A: Another answer.
Topic: Custom Topic Override
```

## Output Formats

- **CSV**: Question, Answer, Topic columns for Anki import
- **Anki TXT**: Tab-separated format for direct import
- **Quizlet TXT**: Question/Answer pairs
- **JSON**: Structured data for custom use
- **Topic Sets**: Separate files grouped by topic

## Examples

```bash
# Study session workflow
python main.py "~/study/aws-exam.md" -o "~/Desktop/aws-study" --all

# Quick Anki import
python main.py "flashcards.md" --anki -o "anki-import"

# Validate before processing
python main.py "new-cards.md" --validate
python main.py "new-cards.md" -o "validated-exports" --csv
```