import re
from collections import Counter

def count_words_in_file(file_path: str):
    """
    Reads a text file, counts word occurrences, and prints them alphabetically.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        words = re.findall(r'\b\w+\b', text.lower())
        word_counts = Counter(words)
        print(f"--- Word Counts for '{file_path}' ---")
        for word, count in sorted(word_counts.items()):
            print(f"{word:15} | {count}")
            
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' could not be found.")
    except IOError:
        print(f"Error: An issue occurred while reading '{file_path}'.")
if __name__ == "__main__":
    sample_filename = "sample_text.txt"
    with open(sample_filename, "w", encoding="utf-8") as temp_file:
        temp_file.write("Hello world! This is a test file. Hello, Python world. Testing, testing, 123.")
    count_words_in_file(sample_filename)