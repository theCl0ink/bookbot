def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
    return file_content

def get_word_count(filepath):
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

def get_char_count(filepath):
    content = get_book_text(filepath)
    content = content.lower()
    char_count = {}

    for char in content:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    return char_count

def get_sorted_list(dict):
    sorted_list = []

    for key in dict:
        sorted_list.append({ "char": key, "num": dict[key] })

    sorted_list = sorted(sorted_list, key=lambda char: char["num"], reverse=True)

    return sorted_list
