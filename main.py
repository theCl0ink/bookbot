from stats import get_word_count, get_char_count

def main():
    frankenstein_path = "./books/frankenstein.txt"
    word_count = get_word_count(frankenstein_path)
    char_count = get_char_count(frankenstein_path)

    print(f"{word_count} words found in the document")
    print(char_count)

main()
