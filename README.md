# Flashcard Converter

Convert markdown flashcards to multiple formats (Anki, Quizlet, CSV, JSON).

## Quick Start

```bash
# Convert any markdown file (all formats)
python main.py "path/to/your/flashcards.md"

# Use custom output directory
python main.py "flashcards.md" -o "my-exports"

# Specific formats only
python main.py "study.md" --csv --anki -o "anki-ready"

# Validate format
python main.py "cards.md" --validate
```

## CLI Usage

```bash
# Any markdown file from anywhere
python main.py "/Users/you/Documents/study.md"
python main.py "~/flashcards/aws.md" -o "~/Desktop/exports"
python main.py "../other-project/cards.md" --json

# All options
python main.py INPUT_FILE [OPTIONS]
  -o, --output-dir DIR    Custom output directory (default: output)
  --csv                   Export to CSV format
  --anki                  Export to Anki format  
  --quizlet               Export to Quizlet format
  --json                  Export to JSON format
  --topics                Create topic-based study sets
  --all                   Export to all formats (default)
  --validate              Only validate markdown format
```

## Markdown Format

```markdown
## Topic Name

### Card 1
**Q: Your question?**
A: Your answer.

### Card 2
**Q: Another question?**
A: Answer with custom topic.
Topic: Custom Topic
```

## Features

- **Flexible input**: Use any markdown file from any location
- **Custom output**: Specify any output directory with `-o`
- **Topic extraction**: From `## headings` or `Topic:` tags
- **Multiple exports**: CSV, Anki, Quizlet, JSON
- **Topic-based sets**: Separate files per topic
- **Format validation**: Check markdown structure
- **Statistics**: Card counts and metrics

## Output Formats

- **CSV**: Question, Answer, Topic columns
- **Anki**: Tab-separated for direct import
- **Quizlet**: Question/Answer pairs
- **JSON**: Structured data
- **Topic sets**: Individual files per topic

## Installation

```bash
# Install dependencies
uv sync

# Run tests
python -m pytest tests/
```