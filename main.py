from stats import count_words

def main():
    frankenstein_path = "./books/frankenstein.txt"
    word_count = count_words(frankenstein_path)
    print(f"{word_count} words found in the document")

main()
