import sys
from stats import get_word_count, get_char_count, get_sorted_list

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    word_count = get_word_count(book_path)
    char_count = get_char_count(book_path)
    sorted_chars = get_sorted_list(char_count)

    print("====================== BOOKBOT ======================")
    print(f"Analyzing book found at {book_path}…")
    print("-------------- Word Count --------------")
    print(f"Found {word_count} total words")
    print("------------ Character Count --------------")
    for char in sorted_chars:
        print(f"{char["char"]}: {char["num"]}")
    print("====================== END ======================")

main()
