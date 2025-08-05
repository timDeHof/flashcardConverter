#!/usr/bin/env python3
import argparse
from src.flashcard_converter import FlashcardConverter

def main():
    parser = argparse.ArgumentParser(description="Convert markdown flashcards to various formats")
    parser.add_argument("input_file", help="Input markdown file")
    parser.add_argument("-o", "--output-dir", default="output", help="Output directory")
    parser.add_argument("--csv", action="store_true", help="Export to CSV")
    parser.add_argument("--anki", action="store_true", help="Export to Anki format")
    parser.add_argument("--quizlet", action="store_true", help="Export to Quizlet format")
    parser.add_argument("--json", action="store_true", help="Export to JSON")
    parser.add_argument("--topics", action="store_true", help="Create topic-based sets")
    parser.add_argument("--all", action="store_true", help="Export to all formats")
    parser.add_argument("--validate", action="store_true", help="Only validate markdown format")
    
    args = parser.parse_args()
    
    converter = FlashcardConverter(args.input_file)
    
    if args.validate:
        converter.validate_format()
        return
    
    if args.all or not any([args.csv, args.anki, args.quizlet, args.json, args.topics]):
        converter.to_csv(f"{args.output_dir}/flashcards.csv")
        converter.to_anki_txt(f"{args.output_dir}/flashcards_anki.txt")
        converter.to_quizlet_txt(f"{args.output_dir}/flashcards_quizlet.txt")
        converter.to_json(f"{args.output_dir}/flashcards.json")
        converter.create_study_sets_by_topic(f"{args.output_dir}/topics")
    else:
        if args.csv:
            converter.to_csv(f"{args.output_dir}/flashcards.csv")
        if args.anki:
            converter.to_anki_txt(f"{args.output_dir}/flashcards_anki.txt")
        if args.quizlet:
            converter.to_quizlet_txt(f"{args.output_dir}/flashcards_quizlet.txt")
        if args.json:
            converter.to_json(f"{args.output_dir}/flashcards.json")
        if args.topics:
            converter.create_study_sets_by_topic(f"{args.output_dir}/topics")
    
    converter.print_stats()

if __name__ == "__main__":
    main()