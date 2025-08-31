from stats import get_word_count, get_char_count, get_sorted_list

def main():
    frankenstein_path = "books/frankenstein.txt"
    word_count = get_word_count(frankenstein_path)
    char_count = get_char_count(frankenstein_path)
    sorted_chars = get_sorted_list(char_count)

    print("====================== BOOKBOT ======================")
    print(f"Analyzing book found at {frankenstein_path}…")
    print("-------------- Word Count --------------")
    print(f"Found {word_count} total words")
    print("------------ Character Count --------------")
    for char in sorted_chars:
        print(f"{char["char"]}: {char["num"]}")
    print("====================== END ======================")

main()
