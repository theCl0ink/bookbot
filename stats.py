def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
    return file_content

def count_words(filepath):
    content = get_book_text(filepath)
    line_list = content.split("\n")
    word_list = []

    for line in line_list:
        temp_word_list = line.split(" ")
        for word in temp_word_list:
            if word != '':
                word_list.append(word)

    word_count = len(word_list)
    return word_count
