def main():
    frankenstein_path = "./books/frankenstein.txt"
    file_content = get_book_text(frankenstein_path)
    word_count = count_words(file_content)
    print(f"{word_count} words found in the document")

def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
    return file_content

def count_words(content):
    line_list = content.split("\n")
    word_list = []

    for line in line_list:
        temp_word_list = line.split(" ")
        for word in temp_word_list:
            if word != '':
                word_list.append(word)

    word_count = len(word_list)
    return word_count

main()
